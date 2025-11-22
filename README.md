# 🤖 LinkedIn Job Searcher with Gradio Interface

An AI-powered job search tool that automatically searches LinkedIn for job postings using browser automation, now with a beautiful Gradio web interface!

## ✨ Features

- 🔍 **Automated LinkedIn Job Search** - AI agent browses LinkedIn automatically
- 🎯 **Smart Filtering** - Search by location, remote work, experience level
- 🧠 **Job Fit Analysis** - AI analyzes job requirements and descriptions
- 💾 **Export Results** - Save search results in various formats
- 🌐 **Beautiful Web Interface** - Easy-to-use Gradio interface
- ⚡ **Quick Examples** - Pre-built search templates
- 📊 **Real-time Results** - Live search progress and results

## 🚀 Quick Start

### 1. Setup

```bash
# Clone or download the project
cd job_searcher

# Run the setup script
python setup.py
```

### 2. Configure API Key

Edit the `.env` file and add your OpenAI API key:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Get your API key from: https://platform.openai.com/api-keys

### 3. Launch the App

```bash
python main.py
```

Choose option 1 for the Gradio web interface, then open your browser to `http://localhost:7860`

## 🎯 How to Use

### Web Interface (Recommended)

1. **Launch the app**: `python main.py` → Choose option 1
2. **Open browser**: Go to `http://localhost:7860`
3. **Enter search criteria**:
   - Job title (e.g., "Machine Learning Engineer")
   - Location (optional, e.g., "New York, NY")
   - Number of jobs to find (1-10)
   - Search type (All Jobs or Remote Only)
4. **Click "Search Jobs"** and wait 1-2 minutes
5. **View results** in the results panel

### Example Searches

Try these pre-built examples:
- **Software Engineer in NYC** - Find software engineering jobs in New York
- **Remote Data Scientist** - Search for remote data science positions
- **Product Manager in SF** - Look for product management roles in San Francisco

## 🔧 Technical Details

### Architecture

- **Frontend**: Gradio web interface
- **Backend**: Python with OpenAI GPT-4o
- **Browser Automation**: browser-use library
- **Job Search**: Direct LinkedIn browsing via AI agent

### Dependencies

- `gradio` - Web interface framework
- `browser-use` - Browser automation
- `openai` - AI language model
- `playwright` - Browser engine
- `python-dotenv` - Environment variables

### API Costs

- Uses OpenAI's GPT-4o model (~$0.01-0.05 per search)
- Monitor usage at: https://platform.openai.com/usage
- Start with small searches to control costs

## 📁 Project Structure

```
job_searcher/
├── gradio_app.py              # Main Gradio web interface
├── linkedin_job_searcher.py   # Core job search functions
├── main.py                    # Application entry point
├── setup.py                   # Setup and installation script
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (create this)
├── linkedin_job_searcher.ipynb # Original Jupyter notebook
└── README.md                  # This file
```

## 🛠️ Development

### Running in Development Mode

```bash
# Install dependencies
pip install -r requirements.txt
playwright install

# Run the Gradio app directly
python gradio_app.py
```

### Customizing the Interface

Edit `gradio_app.py` to:
- Change the theme or styling
- Add new input fields
- Modify the layout
- Add new example searches

### Adding New Search Types

Edit `linkedin_job_searcher.py` to:
- Add new search functions
- Modify search parameters
- Add result formatting options

## 🚨 Troubleshooting

### Common Issues

**"OpenAI API key is required"**
- Make sure your `.env` file has `OPENAI_API_KEY=your_key_here`
- Restart the application after adding the key

**"playwright not found"**
- Run: `playwright install`
- Make sure Playwright is in your PATH

**"Search is slow"**
- This is expected - the agent actually browses LinkedIn
- Reduce the number of jobs to find (1-3 for faster results)
- Each search takes 1-2 minutes

**"No results returned"**
- Try different job titles or locations
- Be more specific or more general depending on results
- Check if LinkedIn is accessible from your network

**"Gradio interface won't load"**
- Make sure port 7860 is available
- Try a different port by editing `gradio_app.py`
- Check firewall settings

### Getting Help

1. Check the console output for error messages
2. Verify your OpenAI API key is valid and has credits
3. Ensure all dependencies are installed correctly
4. Try the setup script: `python setup.py`

## 📊 Performance Tips

- **Start small**: Begin with 1-3 jobs to test
- **Be specific**: More specific job titles get better results
- **Use filters**: Apply location filters to narrow results
- **Monitor costs**: Check your OpenAI usage regularly
- **Rate limiting**: Don't run too many searches in quick succession

## 🔒 Privacy & Terms

- This tool uses publicly visible LinkedIn data only
- No login credentials are required or stored
- Respect LinkedIn's terms of service and rate limits
- This is for educational and personal use

## 🎉 What's Next?

### Potential Enhancements

- **Job Application Tracking** - Track application status
- **Salary Analysis** - Compare salaries across locations
- **Market Trends** - Analyze job market trends over time
- **Email Alerts** - Daily job alert system
- **Resume Matching** - AI-powered resume-job matching
- **Company Research** - Detailed company information
- **Interview Prep** - AI-generated interview questions

### Contributing

Feel free to:
- Add new features
- Improve the UI/UX
- Optimize performance
- Add more job sites
- Enhance error handling

---

**Happy Job Hunting! 🎉**

*Remember: This tool is for educational purposes. Be respectful of LinkedIn's terms of service and rate limits.*







