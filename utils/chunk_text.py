def chunk_text(text, chunk_size=1000, overlap=100):
    """
    Split long text into manageable chunks with overlap.
    
    NOTE: This function is provided for legacy compatibility. Modern LLMs can handle
    long text context windows (128K+ tokens), so chunking is often unnecessary.
    Consider using the full text directly unless you have specific requirements.
    
    For YouTube transcripts and most modern use cases, you should use the full text
    without chunking to maintain context and improve comprehension.
    
    Args:
        text (str): The text to chunk
        chunk_size (int): Maximum size of each chunk in characters (legacy parameter)
        overlap (int): Number of characters to overlap between chunks (legacy parameter)
        
    Returns:
        list: List of text chunks (usually just [text] for modern usage)
    """
    if not text or len(text) <= chunk_size:
        return [text] if text else []
    
    chunks = []
    start = 0
    
    while start < len(text):
        # Calculate end position
        end = start + chunk_size
        
        # If this is the last chunk, take everything remaining
        if end >= len(text):
            chunks.append(text[start:])
            break
        
        # Try to break at a sentence boundary
        chunk = text[start:end]
        
        # Look for sentence endings near the end of the chunk
        sentence_endings = ['.', '!', '?', '\n']
        best_break = -1
        
        # Search backwards from the end for a good breaking point
        for i in range(min(200, len(chunk) - 1), 0, -1):
            if chunk[i] in sentence_endings:
                best_break = i + 1
                break
        
        if best_break > 0:
            # Use the sentence boundary
            chunks.append(chunk[:best_break])
            start = start + best_break - overlap
        else:
            # No good sentence boundary, break at chunk_size
            chunks.append(chunk)
            start = end - overlap
        
        # Ensure we don't go backwards
        if start <= 0:
            start = end
    
    # Remove empty chunks and strip whitespace
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
    
    return chunks

def chunk_by_paragraphs(text, max_paragraphs_per_chunk=3):
    """
    Split text by paragraphs, grouping paragraphs into chunks.
    
    Args:
        text (str): The text to chunk
        max_paragraphs_per_chunk (int): Maximum number of paragraphs per chunk
        
    Returns:
        list: List of text chunks
    """
    if not text:
        return []
    
    # Split by paragraphs
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    
    if not paragraphs:
        return [text] if text.strip() else []
    
    chunks = []
    current_chunk = []
    current_length = 0
    
    for paragraph in paragraphs:
        # If adding this paragraph would exceed the limit and we have content, start a new chunk
        if (len(current_chunk) >= max_paragraphs_per_chunk or 
            (current_length + len(paragraph) > 2000 and current_chunk)):
            
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
                current_chunk = []
                current_length = 0
        
        current_chunk.append(paragraph)
        current_length += len(paragraph)
    
    # Add the last chunk if it has content
    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))
    
    return chunks

def estimate_reading_time(text, words_per_minute=200):
    """
    Estimate reading time for a text.
    
    Args:
        text (str): The text to analyze
        words_per_minute (int): Average reading speed
        
    Returns:
        float: Estimated reading time in minutes
    """
    if not text:
        return 0
    
    word_count = len(text.split())
    return word_count / words_per_minute

if __name__ == "__main__":
    # Test the chunking functions
    sample_text = """
    This is the first paragraph of our sample text. It contains some basic information about the topic we're discussing.
    
    This is the second paragraph. It continues the discussion and provides more details about the subject matter.
    
    Here's the third paragraph with additional information. This paragraph might contain more complex sentences and ideas.
    
    The fourth paragraph introduces new concepts and builds upon what we've discussed so far in this text.
    
    Finally, the fifth paragraph concludes our discussion and summarizes the key points we've covered throughout this sample text.
    
    This is an additional paragraph to make the text longer for better testing of our chunking functionality.
    
    And here's one more paragraph to ensure we have enough content to properly test the chunking algorithms.
    """
    
    print("Testing chunk_text function:")
    chunks = chunk_text(sample_text, chunk_size=200, overlap=50)
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}: {len(chunk)} chars")
        print(f"Content: {chunk[:100]}...")
        print()
    
    print("\nTesting chunk_by_paragraphs function:")
    para_chunks = chunk_by_paragraphs(sample_text, max_paragraphs_per_chunk=2)
    for i, chunk in enumerate(para_chunks):
        print(f"Paragraph Chunk {i+1}: {len(chunk)} chars")
        print(f"Content: {chunk[:100]}...")
        print()
    
    print(f"Estimated reading time: {estimate_reading_time(sample_text):.1f} minutes")
