def generate_html_summary(summary_data):
    """
    Generate a beautiful HTML page for the YouTube video summary.
    
    Args:
        summary_data (dict): Dictionary containing all summary data
        
    Returns:
        str: Complete HTML page content
    """
    
    html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{video_title} - Summary for Kids</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Comic Sans MS', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        .header {{
            text-align: center;
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-bottom: 30px;
            position: relative;
            overflow: hidden;
        }}
        
        .header::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 5px;
            background: linear-gradient(90deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4);
            background-size: 300% 100%;
            animation: rainbow 3s ease-in-out infinite;
        }}
        
        @keyframes rainbow {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}
        
        h1 {{
            color: #2c3e50;
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }}
        
        .subtitle {{
            color: #7f8c8d;
            font-size: 1.2em;
            margin-bottom: 20px;
        }}
        
        .video-info {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            border-left: 5px solid #4ecdc4;
        }}
        
        .topics-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 25px;
            margin-top: 30px;
        }}
        
        .topic-card {{
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            position: relative;
            overflow: hidden;
        }}
        
        .topic-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
        }}
        
        .topic-number {{
            position: absolute;
            top: 10px;
            right: 15px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            width: 30px;
            height: 30px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 0.9em;
        }}
        
        .topic-title {{
            color: #2c3e50;
            font-size: 1.4em;
            margin-bottom: 15px;
            padding-right: 40px;
            font-weight: bold;
        }}
        
        .topic-explanation {{
            background: #e8f5e8;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            border-left: 5px solid #27ae60;
        }}
        
        .qa-section {{
            background: #fff3cd;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #ffc107;
        }}
        
        .qa-title {{
            color: #856404;
            font-size: 1.1em;
            margin-bottom: 15px;
            font-weight: bold;
        }}
        
        .question {{
            color: #2c3e50;
            font-weight: bold;
            margin-bottom: 8px;
            font-size: 1.05em;
        }}
        
        .answer {{
            color: #555;
            margin-bottom: 15px;
            padding-left: 20px;
            border-left: 3px solid #ddd;
        }}
        
        .emoji {{
            font-size: 1.2em;
            margin-right: 5px;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            background: white;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }}
        
        .fun-fact {{
            background: #ffeaa7;
            padding: 15px;
            border-radius: 10px;
            margin: 20px 0;
            text-align: center;
            font-style: italic;
            border: 2px dashed #fdcb6e;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
            }}
            
            h1 {{
                font-size: 2em;
            }}
            
            .topics-container {{
                grid-template-columns: 1fr;
                gap: 20px;
            }}
            
            .topic-card {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1><span class="emoji">🎬</span> {video_title}</h1>
            <p class="subtitle">A fun summary made just for kids! 🌟</p>
            <div class="video-info">
                <strong><span class="emoji">📺</span> Original Video:</strong> {youtube_url}<br>
                <strong><span class="emoji">📚</span> Topics Covered:</strong> {num_topics} amazing topics<br>
                <strong><span class="emoji">❓</span> Questions:</strong> {num_questions} fun questions to test your knowledge!
            </div>
        </div>
        
        <div class="fun-fact">
            <span class="emoji">💡</span> <strong>Fun Fact:</strong> Learning new things helps your brain grow stronger, just like muscles grow when you exercise!
        </div>
        
        <div class="topics-container">
            {topic_cards}
        </div>
        
        <div class="footer">
            <p><span class="emoji">🌈</span> Hope you enjoyed learning today! Remember, every expert was once a beginner!</p>
            <p><span class="emoji">🚀</span> Keep being curious and keep exploring the amazing world around you!</p>
        </div>
    </div>
    
    <script>
        // Add some interactivity
        document.addEventListener('DOMContentLoaded', function() {{
            const cards = document.querySelectorAll('.topic-card');
            
            cards.forEach((card, index) => {{
                card.style.animationDelay = (index * 0.1) + 's';
                card.style.animation = 'fadeInUp 0.6s ease forwards';
            }});
        }});
        
        // Add fadeInUp animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes fadeInUp {{
                from {{
                    opacity: 0;
                    transform: translateY(30px);
                }}
                to {{
                    opacity: 1;
                    transform: translateY(0);
                }}
            }}
        `;
        document.head.appendChild(style);
    </script>
</body>
</html>
    """
    
    # Generate topic cards HTML
    topic_cards = ""
    total_questions = 0
    
    for i, topic in enumerate(summary_data.get('simplified_content', {}).get('topics', []), 1):
        topic_title = topic.get('title', f'Topic {i}')
        explanation = topic.get('explanation', 'This topic is super interesting!')
        qa_pairs = topic.get('qa_pairs', [])
        
        total_questions += len(qa_pairs)
        
        # Generate Q&A HTML for this topic
        qa_html = ""
        for qa in qa_pairs:
            question = qa.get('question', 'What did we learn?')
            answer = qa.get('answer', 'Something amazing!')
            qa_html += f"""
            <div class="question"><span class="emoji">❓</span> {question}</div>
            <div class="answer"><span class="emoji">💬</span> {answer}</div>
            """
        
        topic_card = f"""
        <div class="topic-card">
            <div class="topic-number">{i}</div>
            <h3 class="topic-title"><span class="emoji">🎯</span> {topic_title}</h3>
            <div class="topic-explanation">
                <strong><span class="emoji">📖</span> What's this about?</strong><br>
                {explanation}
            </div>
            <div class="qa-section">
                <div class="qa-title"><span class="emoji">🎮</span> Fun Questions & Answers!</div>
                {qa_html}
            </div>
        </div>
        """
        
        topic_cards += topic_card
    
    # Fill in the template
    html_content = html_template.format(
        video_title=summary_data.get('video_title', 'Amazing YouTube Video'),
        youtube_url=summary_data.get('youtube_url', ''),
        num_topics=len(summary_data.get('simplified_content', {}).get('topics', [])),
        num_questions=total_questions,
        topic_cards=topic_cards
    )
    
    return html_content

def save_html_file(html_content, filename="youtube_summary.html"):
    """
    Save HTML content to a file.
    
    Args:
        html_content (str): HTML content to save
        filename (str): Name of the file to save
        
    Returns:
        str: Path to the saved file
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return filename
    except Exception as e:
        print(f"Error saving HTML file: {e}")
        return None

if __name__ == "__main__":
    # Test the HTML generation with sample data
    sample_data = {
        'video_title': 'Learn About Space for Kids!',
        'youtube_url': 'https://www.youtube.com/watch?v=example',
        'simplified_content': {
            'topics': [
                {
                    'title': 'The Sun is a Star',
                    'explanation': 'The Sun is like a giant ball of fire in the sky that gives us light and warmth. It\'s so big that you could fit 1 million Earths inside it!',
                    'qa_pairs': [
                        {
                            'question': 'What is the Sun made of?',
                            'answer': 'The Sun is made of very hot gases, mostly hydrogen and helium!'
                        },
                        {
                            'question': 'Why is the Sun important for us?',
                            'answer': 'The Sun gives us light to see and warmth to live. Plants need sunlight to make food too!'
                        }
                    ]
                },
                {
                    'title': 'Planets Go Round the Sun',
                    'explanation': 'Planets are like big balls that dance around the Sun in circles. Earth is one of these planets, and we live on it!',
                    'qa_pairs': [
                        {
                            'question': 'How many planets are there?',
                            'answer': 'There are 8 planets in our solar system: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune!'
                        },
                        {
                            'question': 'Which planet do we live on?',
                            'answer': 'We live on Earth, the third planet from the Sun!'
                        }
                    ]
                }
            ]
        }
    }
    
    html = generate_html_summary(sample_data)
    filename = save_html_file(html)
    
    if filename:
        print(f"HTML file saved as: {filename}")
        print("You can open this file in your web browser to see the summary!")
    else:
        print("Failed to save HTML file")
