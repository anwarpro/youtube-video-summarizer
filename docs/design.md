# Design Doc: YouTube Video Summarizer

> Please DON'T remove notes for AI

## Requirements

> Notes for AI: Keep it simple and clear.
> If the requirements are abstract, write concrete user stories

### User Stories:
1. As a user, I want to input a YouTube video link and get a comprehensive summary
2. As a user, I want to understand the main topics discussed in the video
3. As a user, I want to have questions and answers for each topic to test my understanding
4. As a user, I want all explanations to be simple enough for a 5-year-old to understand
5. As a user, I want to see the results in a beautiful HTML page that's easy to read

### Technical Requirements:
- Extract transcript from YouTube videos using modern youtube-transcript-api
- Process transcripts efficiently (chunking optional for modern LLMs)
- Extract interesting topics from content
- Generate relevant Q&A pairs for each topic
- Simplify complex explanations for young audiences
- Create responsive HTML visualization with proper error handling

## Flow Design

> Notes for AI:
> 1. Consider the design patterns of agent, map-reduce, rag, and workflow. Apply them if they fit.
> 2. Present a concise, high-level description of the workflow.

### Applicable Design Pattern:

1. **Workflow**: Sequential processing pipeline for video analysis
2. **Map Reduce**: Process transcript chunks in parallel, then combine results
3. **Structured Output**: Generate consistent Q&A and summary formats

### Map Reduce Design Pattern

The Map Reduce pattern is perfect for processing large YouTube video transcripts efficiently:

**Map Phase**: 
- Split the transcript into manageable chunks
- Process each chunk independently to extract topics
- Generate Q&A pairs for each topic in parallel

**Reduce Phase**:
- Combine all extracted topics into a comprehensive list
- Merge Q&A pairs by topic to avoid duplication
- Create a unified summary and simplified content

### Flow high-level Design:

1. **GetYouTubeNode**: Get YouTube URL from user input
2. **TranscribeNode**: Extract video transcript using YouTube API
3. **ChunkNode**: Break long transcript into manageable chunks
4. **MapExtractTopicsNode**: Extract interesting topics from each chunk (Map Phase)
5. **MapGenerateQANode**: Generate questions and answers for each topic (Map Phase)
6. **ReduceCombineTopicsNode**: Combine and deduplicate topics (Reduce Phase)
7. **ReduceCombineQANode**: Merge Q&A pairs by topic (Reduce Phase)
8. **SimplifyNode**: Simplify all content for 5-year-old understanding
9. **GenerateHTMLNode**: Create beautiful HTML visualization page

```mermaid
flowchart TD
    input[Get YouTube URL] --> transcribe[Extract Transcript]
    transcribe --> chunk[Chunk Transcript]
    
    subgraph MapPhase[Map Phase - Parallel Processing]
        chunk --> mapTopics[Map: Extract Topics]
        chunk --> mapQA[Map: Generate Q&A]
    end
    
    subgraph ReducePhase[Reduce Phase - Combine Results]
        mapTopics --> reduceTopics[Reduce: Combine Topics]
        mapQA --> reduceQA[Reduce: Combine Q&A]
    end
    
    reduceTopics --> simplify[Simplify for 5-year-old]
    reduceQA --> simplify
    simplify --> html[Generate HTML]
```

### Batch Processing for Topics

Each topic is processed independently through the batch nodes:

1. **MapExtractTopicsNode (BatchNode)**:
   - Processes each transcript chunk separately
   - Extracts topics from each chunk in parallel
   - Returns list of topic results

2. **MapGenerateQANode (BatchNode)**:
   - Takes each extracted topic as input
   - Generates Q&A pairs for each topic independently
   - Processes multiple topics simultaneously

3. **ReduceCombineTopicsNode (Node)**:
   - Aggregates all topics from the map phase
   - Removes duplicates and merges similar topics
   - Creates final topic list

4. **ReduceCombineQANode (Node)**:
   - Groups Q&A pairs by topic
   - Ensures comprehensive coverage without redundancy
   - Produces final Q&A structure

## Utility Functions

> Notes for AI:
> 1. Understand the utility function definition thoroughly by reviewing the doc.
> 2. Include only the necessary utility functions, based on nodes in the flow.

1. **Call LLM** (`utils/call_llm.py`)
   - *Input*: prompt (str)
   - *Output*: response (str)
   - Generally used by most nodes for LLM tasks

2. **Get YouTube Transcript** (`utils/get_youtube_transcript.py`)
   - *Input*: YouTube URL (str), preferred_language (str, optional)
   - *Output*: Dictionary with transcript, metadata, and error handling
   - Uses modern youtube-transcript-api with robust error handling and language fallback
   - Extracts video metadata (title, duration, available languages)

3. **Chunk Text** (`utils/chunk_text.py`)
   - *Input*: Long text (str), chunk_size (int, optional)
   - *Output*: List of text chunks (list)
   - Legacy functionality for backward compatibility
   - Note: Modern LLMs with 128K+ token context can often process full transcripts without chunking
   - Provides paragraph-based alternative chunking for better context preservation

4. **Generate HTML** (`utils/generate_html.py`)
   - *Input*: Summary data (dict)
   - *Output*: HTML content (str)
   - Used to create final visualization page

## Node Design

### Shared Store

> Notes for AI: Try to minimize data redundancy

The shared store structure is organized as follows:

```python
shared = {
    "youtube_url": str,           # Input YouTube video URL
    "video_title": str,           # Extracted video title
    "transcript": str,            # Full video transcript
    "video_metadata": dict,       # Enhanced video metadata (duration, languages, etc.)
    "chunks": list,               # List of text chunks (optional for modern LLMs)
    "topics": list,               # Extracted topics with metadata
    "qa_pairs": list,             # Q&A pairs for each topic
    "simplified_content": dict,   # Simplified explanations
    "html_output": str            # Final HTML page
}
```

**Enhanced Metadata Structure:**
```python
video_metadata = {
    "title": str,                 # Video title
    "duration": float,            # Video duration in seconds
    "available_languages": list,  # List of available transcript languages
    "selected_language": str,     # Language used for transcript extraction
    "word_count": int,           # Total word count in transcript
    "reading_time": float        # Estimated reading time in minutes
}
```

### Node Steps

> Notes for AI: Carefully decide whether to use Batch/Async Node/Flow.

1. **GetYouTubeNode**
   - *Purpose*: Get YouTube URL from user input
   - *Type*: Regular
   - *Steps*:
     - *prep*: Get user input for YouTube URL
     - *exec*: Validate URL format
     - *post*: Store URL in shared store

2. **TranscribeNode**
   - *Purpose*: Extract video transcript
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read YouTube URL from shared store
     - *exec*: Call YouTube transcript utility
     - *post*: Store transcript and video title

3. **ChunkNode**
   - *Purpose*: Break transcript into manageable chunks
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read transcript from shared store
     - *exec*: Call text chunking utility
     - *post*: Store chunks list

4. **MapExtractTopicsNode** (Map Phase)
   - *Purpose*: Extract interesting topics from each chunk in parallel
   - *Type*: Batch
   - *Steps*:
     - *prep*: Read chunks from shared store, return list of chunks
     - *exec*: Extract topics from each chunk using LLM independently
     - *post*: Combine all extracted topics and store in shared store

5. **MapGenerateQANode** (Map Phase)
   - *Purpose*: Generate questions and answers for each topic in parallel
   - *Type*: Batch
   - *Steps*:
     - *prep*: Read topics from shared store, return list of topics
     - *exec*: Generate Q&A pairs for each topic using LLM independently
     - *post*: Combine all Q&A pairs and store in shared store

6. **ReduceCombineTopicsNode** (Reduce Phase)
   - *Purpose*: Combine and deduplicate topics from map phase
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read all extracted topics from shared store
     - *exec*: Merge similar topics, remove duplicates, rank by importance
     - *post*: Store final consolidated topic list

7. **ReduceCombineQANode** (Reduce Phase)
   - *Purpose*: Merge Q&A pairs by topic and ensure comprehensive coverage
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read all Q&A pairs and consolidated topics from shared store
     - *exec*: Group Q&A by topic, remove redundancy, ensure quality
     - *post*: Store final organized Q&A structure

8. **SimplifyNode**
   - *Purpose*: Simplify content for 5-year-old understanding
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read consolidated topics and Q&A from shared store
     - *exec*: Simplify all content using LLM
     - *post*: Store simplified content

9. **GenerateHTMLNode**
   - *Purpose*: Create final HTML visualization
   - *Type*: Regular
   - *Steps*:
     - *prep*: Read simplified content from shared store
     - *exec*: Generate HTML page using utility
     - *post*: Store and save HTML output
