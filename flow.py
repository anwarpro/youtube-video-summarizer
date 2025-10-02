from pocketflow import Flow
from nodes import (
    GetYouTubeUrlNode, 
    TranscriptExtractionNode, 
    ContentSimplificationNode, 
    HTMLGenerationNode,
    ErrorHandlingNode
)

def create_youtube_summary_flow():
    """Create and return a YouTube video summarization flow."""
    
    # Create nodes
    get_url_node = GetYouTubeUrlNode()
    transcript_node = TranscriptExtractionNode(max_retries=2, wait=3)
    simplify_node = ContentSimplificationNode(max_retries=2, wait=5)
    html_node = HTMLGenerationNode()
    error_node = ErrorHandlingNode()
    
    # Connect nodes in sequence
    get_url_node >> transcript_node
    transcript_node - "default" >> simplify_node
    transcript_node - "error" >> error_node
    simplify_node - "default" >> html_node
    
    # Create flow starting with URL input
    return Flow(start=get_url_node)

def create_qa_flow():
    """Legacy QA flow - kept for compatibility."""
    from nodes import GetQuestionNode, AnswerNode
    
    # Create nodes
    get_question_node = GetQuestionNode()
    answer_node = AnswerNode()
    
    # Connect nodes in sequence
    get_question_node >> answer_node
    
    # Create flow starting with input node
    return Flow(start=get_question_node)

# Create the main YouTube summary flow
youtube_summary_flow = create_youtube_summary_flow()

# Keep the old QA flow for backward compatibility
qa_flow = create_qa_flow()
