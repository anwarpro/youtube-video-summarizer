import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    VideoUnavailable,
    NoTranscriptFound
)

def get_youtube_transcript(youtube_url, language='en'):
    """
    Extract transcript from a YouTube video using youtube-transcript-api.
    
    Args:
        youtube_url (str): YouTube video URL
        language (str): Preferred language code (default: 'en')
        
    Returns:
        tuple: (transcript_text, video_title, metadata)
    """
    try:
        # Extract video ID from URL
        video_id = extract_video_id(youtube_url)
        if not video_id:
            raise ValueError("Invalid YouTube URL")
        
        # Get transcript using youtube-transcript-api
        transcript_data = get_transcript_data(video_id, language)
        if not transcript_data:
            return None, None, None
        
        # Combine transcript text
        transcript_text = combine_transcript_text(transcript_data)
        
        # Get video metadata
        metadata = get_video_metadata(video_id, transcript_data)
        
        return transcript_text, metadata.get('title', f"YouTube Video: {video_id}"), metadata
        
    except Exception as e:
        print(f"Error extracting transcript: {e}")
        return None, None, None

def extract_video_id(youtube_url):
    """Extract video ID from YouTube URL."""
    patterns = [
        r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})',
        r'youtube\.com/watch\?.*v=([a-zA-Z0-9_-]{11})'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, youtube_url)
        if match:
            return match.group(1)
    
    return None

def get_transcript_data(video_id, language='en'):
    """
    Get transcript data using youtube-transcript-api.
    
    Args:
        video_id (str): YouTube video ID
        language (str): Preferred language code
        
    Returns:
        list: List of transcript segments or None if failed
    """
    try:
        # Create API instance
        ytt_api = YouTubeTranscriptApi()
        
        # Try to get transcript in preferred language
        transcript_list = ytt_api.list(video_id)
        
        # Try to find transcript in preferred language
        try:
            transcript = transcript_list.find_transcript([language])
            return transcript.fetch()
        except:
            pass
        
        # Try to get any available transcript
        for transcript in transcript_list:
            try:
                return transcript.fetch()
            except:
                continue
                    
    except NoTranscriptFound:
        print(f"No transcript found for language: {language}")
        return None
            
    except TranscriptsDisabled:
        print("Transcripts are disabled for this video")
        return None
        
    except VideoUnavailable:
        print("Video is unavailable")
        return None
        
    except Exception as e:
        print(f"Error getting transcript data: {e}")
        return None

def combine_transcript_text(transcript_data):
    """
    Combine transcript segments into a single text string.
    Modern models can handle long text, so we don't need to chunk.
    
    Args:
        transcript_data (list): List of transcript segments
        
    Returns:
        str: Combined transcript text
    """
    if not transcript_data:
        return ""
    
    # Combine all text segments with proper spacing
    text_segments = []
    for segment in transcript_data:
        # Handle both dict and object access
        if hasattr(segment, 'text'):
            text = segment.text.strip()
        elif isinstance(segment, dict):
            text = segment.get('text', '').strip()
        else:
            continue
            
        if text:
            text_segments.append(text)
    
    # Join with spaces and clean up extra whitespace
    combined_text = ' '.join(text_segments)
    
    # Clean up multiple spaces and line breaks
    combined_text = re.sub(r'\s+', ' ', combined_text)
    combined_text = combined_text.strip()
    
    return combined_text

def get_video_metadata(video_id, transcript_data):
    """
    Extract metadata from video and transcript.
    
    Args:
        video_id (str): YouTube video ID
        transcript_data (list): Transcript data
        
    Returns:
        dict: Video metadata
    """
    metadata = {
        'video_id': video_id,
        'title': f"YouTube Video: {video_id}",
        'duration': 0,
        'language': 'unknown',
        'segment_count': len(transcript_data) if transcript_data else 0,
        'word_count': 0
    }
    
    if transcript_data:
        # Calculate duration and word count
        total_duration = 0
        total_words = 0
        
        for segment in transcript_data:
            # Handle both dict and object access
            if hasattr(segment, 'start') and hasattr(segment, 'duration') and hasattr(segment, 'text'):
                start_time = segment.start
                duration = segment.duration
                text = segment.text
            elif isinstance(segment, dict):
                start_time = segment.get('start', 0)
                duration = segment.get('duration', 0)
                text = segment.get('text', '')
            else:
                continue
                
            total_duration = max(total_duration, start_time + duration)
            total_words += len(text.split())
        
        metadata.update({
            'duration': total_duration,
            'word_count': total_words,
            'estimated_reading_time': total_words / 200  # Assuming 200 WPM
        })
    
    return metadata

def get_available_languages(video_id):
    """
    Get list of available transcript languages for a video.
    
    Args:
        video_id (str): YouTube video ID
        
    Returns:
        list: List of available language codes
    """
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_list = ytt_api.list(video_id)
        languages = []
        
        for transcript in transcript_list:
            languages.append({
                'language': getattr(transcript, 'language', 'unknown'),
                'language_code': getattr(transcript, 'language_code', 'unknown'),
                'is_generated': getattr(transcript, 'is_generated', False),
                'is_manually_created': getattr(transcript, 'is_manually_created', False)
            })
        
        return languages
        
    except Exception as e:
        print(f"Error getting available languages: {e}")
        return []

if __name__ == "__main__":
    # Test the function
    test_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    transcript, title, metadata = get_youtube_transcript(test_url)
    
    if transcript:
        print(f"Video Title: {title}")
        print(f"Transcript length: {len(transcript)} characters")
        print(f"Word count: {metadata.get('word_count', 0)}")
        print(f"Duration: {metadata.get('duration', 0)} seconds")
        print(f"Estimated reading time: {metadata.get('estimated_reading_time', 0):.1f} minutes")
        print(f"First 200 characters: {transcript[:200]}...")
        
        # Test available languages
        video_id = extract_video_id(test_url)
        languages = get_available_languages(video_id)
        print(f"Available languages: {len(languages)}")
        for lang in languages[:3]:  # Show first 3
            print(f"  - {lang['language']} ({lang['language_code']}) - {'Generated' if lang['is_generated'] else 'Manual'}")
    else:
        print("Failed to extract transcript")
