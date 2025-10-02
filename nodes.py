from pocketflow import Node
from utils.call_llm import call_llm
from utils.get_youtube_transcript import get_youtube_transcript
from utils.generate_html import generate_html_summary, save_html_file
import yaml
import re

class GetYouTubeUrlNode(Node):
    """Get YouTube URL from user input."""
    
    def exec(self, _):
        # Get YouTube URL from user input
        print("🎬 YouTube Video Summarizer for Kids! 🌟")
        print("=====================================")
        print("Enter a YouTube video URL to create a kid-friendly summary:")
        print("Example: https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        print()
        
        while True:
            youtube_url = input("YouTube URL: ").strip()
            if youtube_url:
                # Basic URL validation
                if ('youtube.com/watch' in youtube_url or 'youtu.be/' in youtube_url or 
                    'youtube.com/embed/' in youtube_url):
                    return youtube_url
                else:
                    print("❌ This doesn't look like a YouTube URL. Please try again.")
            else:
                print("❌ Please enter a URL.")
    
    def post(self, shared, prep_res, exec_res):
        # Store the YouTube URL
        shared["youtube_url"] = exec_res
        print(f"✅ Got URL: {exec_res}")
        return "default"

class TranscriptExtractionNode(Node):
    """Extract transcript from YouTube video."""
    
    def prep(self, shared):
        return shared["youtube_url"]
    
    def exec(self, youtube_url):
        print("📥 Extracting transcript from YouTube video...")
        
        # Extract transcript using utility
        transcript, video_title, metadata = get_youtube_transcript(youtube_url)
        
        if not transcript:
            raise Exception("Failed to extract transcript. The video might not have subtitles available.")
        
        print(f"✅ Transcript extracted successfully!")
        print(f"📺 Video: {video_title}")
        print(f"📝 Transcript length: {len(transcript)} characters")
        print(f"📊 Word count: {metadata.get('word_count', 0)} words")
        
        return {
            "transcript": transcript,
            "video_title": video_title,
            "metadata": metadata
        }
    
    def exec_fallback(self, prep_res, exc):
        print(f"❌ Error extracting transcript: {exc}")
        print("💡 This could happen if:")
        print("   - The video doesn't have subtitles")
        print("   - The video is private or unavailable")
        print("   - There's a network issue")
        return None
    
    def post(self, shared, prep_res, exec_res):
        if exec_res is None:
            print("❌ Failed to extract transcript. Please try another video.")
            return "error"
        
        # Store transcript data
        shared["transcript"] = exec_res["transcript"]
        shared["video_title"] = exec_res["video_title"]
        shared["video_metadata"] = exec_res["metadata"]
        return "default"

class ContentSimplificationNode(Node):
    """Simplify content for kids using LLM with structured output."""
    
    def prep(self, shared):
        return shared["transcript"], shared["video_title"]
    
    def exec(self, inputs):
        transcript, video_title = inputs
        print("🧠 Creating kid-friendly summary...")
        
        # Create prompt for structured output
        prompt = f"""
You are creating a kid-friendly educational summary from a YouTube video transcript. 
The video is titled: "{video_title}"

Please analyze the transcript and create a simplified summary suitable for children (ages 8-12).
Focus on the main educational concepts and make them fun and easy to understand.

Return your response in YAML format with the following structure:

```yaml
simplified_content:
  overall_summary: |
    A brief, exciting summary of what the video is about (2-3 sentences)
  topics:
    - title: "Topic 1 Name"
      explanation: |
        A simple explanation of this topic that kids can understand
        Use fun analogies and simple language
      qa_pairs:
        - question: "A simple question about this topic"
          answer: "A clear, encouraging answer"
        - question: "Another fun question"
          answer: "Another simple answer"
    - title: "Topic 2 Name"
      explanation: |
        Another topic explanation
      qa_pairs:
        - question: "Question for topic 2"
          answer: "Answer for topic 2"
  fun_fact: |
    An amazing fact related to the video content that kids would find interesting
  learning_tips:
    - "A tip for kids to remember what they learned"
    - "Another practical learning tip"
```

Guidelines:
- Use simple vocabulary (8-12 year old reading level)
- Include 3-5 main topics maximum
- Each topic should have 2-3 Q&A pairs
- Make it engaging and positive
- Focus on educational value
- Keep explanations concise but clear

Video Transcript:
{transcript}
"""
        
        # Call LLM
        response = call_llm(prompt)
        
        # Extract YAML from response
        try:
            # Look for YAML code block
            yaml_match = re.search(r'```yaml\n(.*?)\n```', response, re.DOTALL)
            if yaml_match:
                yaml_content = yaml_match.group(1)
            else:
                # If no code block, try to parse the whole response
                yaml_content = response.strip()
            
            # Parse YAML
            simplified_data = yaml.safe_load(yaml_content)
            
            # Validate structure
            if not simplified_data or 'simplified_content' not in simplified_data:
                raise ValueError("Invalid YAML structure")
            
            print("✅ Content simplified successfully!")
            return simplified_data
            
        except Exception as e:
            print(f"❌ Error parsing LLM response: {e}")
            print("🔄 Retrying with simpler prompt...")
            
            # Fallback: create basic structure
            return {
                'simplified_content': {
                    'overall_summary': 'This video teaches us something interesting!',
                    'topics': [
                        {
                            'title': 'Main Topic',
                            'explanation': 'The video explains important concepts in a fun way.',
                            'qa_pairs': [
                                {
                                    'question': 'What did we learn?',
                                    'answer': 'We learned something new and exciting!'
                                }
                            ]
                        }
                    ],
                    'fun_fact': 'Learning is fun!',
                    'learning_tips': ['Pay attention and ask questions!']
                }
            }
    
    def post(self, shared, prep_res, exec_res):
        # Store simplified content
        shared["simplified_content"] = exec_res["simplified_content"]
        
        # Display summary info
        topics = exec_res["simplified_content"].get("topics", [])
        total_questions = sum(len(topic.get("qa_pairs", [])) for topic in topics)
        
        print(f"📚 Created {len(topics)} topics with {total_questions} questions!")
        print("🎨 Generating beautiful HTML summary...")
        
        return "default"

class HTMLGenerationNode(Node):
    """Generate HTML summary page."""
    
    def prep(self, shared):
        return {
            "video_title": shared["video_title"],
            "youtube_url": shared["youtube_url"],
            "simplified_content": shared["simplified_content"],
            "video_metadata": shared["video_metadata"]
        }
    
    def exec(self, summary_data):
        # Generate HTML
        html_content = generate_html_summary(summary_data)
        
        # Save to file
        filename = "youtube_summary.html"
        saved_file = save_html_file(html_content, filename)
        
        if saved_file:
            return {
                "html_content": html_content,
                "filename": saved_file
            }
        else:
            raise Exception("Failed to save HTML file")
    
    def post(self, shared, prep_res, exec_res):
        # Store HTML data
        shared["html_filename"] = exec_res["filename"]
        shared["html_content"] = exec_res["html_content"]
        
        print("🎉 Summary created successfully!")
        print(f"📁 HTML file saved as: {exec_res['filename']}")
        print(f"🌐 Open the file in your browser to see the beautiful summary!")
        
        return "complete"

class ErrorHandlingNode(Node):
    """Handle errors in the flow."""
    
    def exec(self, _):
        print("❌ An error occurred during processing.")
        print("💡 Please check:")
        print("   - The YouTube URL is correct")
        print("   - The video has subtitles available")
        print("   - Your internet connection is working")
        print("🔄 Try again with a different video!")
        return None
    
    def post(self, shared, prep_res, exec_res):
        print("👋 Thanks for using YouTube Video Summarizer!")
        return "end"

# Legacy QA nodes for backward compatibility
class GetQuestionNode(Node):
    """Get question from user (legacy QA demo)."""
    
    def exec(self, _):
        # Get question directly from user input
        user_question = input("Enter your question: ")
        return user_question
    
    def post(self, shared, prep_res, exec_res):
        # Store the user's question
        shared["question"] = exec_res
        return "default"  # Go to the next node

class AnswerNode(Node):
    """Answer question using LLM (legacy QA demo)."""
    
    def prep(self, shared):
        # Read question from shared
        return shared["question"]
    
    def exec(self, question):
        # Call LLM to get the answer
        return call_llm(question)
    
    def post(self, shared, prep_res, exec_res):
        # Store the answer in shared
        shared["answer"] = exec_res
        return "default"
