# Notebook Design: Agent-Based Job Filter (Alternative to filtered_jobs.ipynb)

## Overview
A **replacement** notebook for `filtered_jobs.ipynb` that uses OpenAI Agents SDK instead of regex to filter Machine Learning Engineer and AI Engineer roles. This notebook reads the same CSV source but applies intelligent agent-based classification.

## Key Differences from filtered_jobs.ipynb

| Aspect | filtered_jobs.ipynb | NEW Agent Notebook |
|--------|---------------------|-------------------|
| Filter Method | Regex patterns | OpenAI Agents SDK |
| File Suffix | `-filtered` | `-filtered-ml` |
| Classification | Pattern matching | Agent reasoning |
| Output | `data-science-filtered-{date}.csv` | `data-science-filtered-ml-{date}.csv` |

## Objectives
1. Read same CSV source (from GitHub: techmap/jobs/data-science.csv)
2. Save original snapshot: `jobs/data-science-original-{date}.csv`
3. Use OpenAI Agents SDK for classification (NO regex for filtering)
4. Save filtered results: `jobs/data-science-filtered-ml-{date}.csv`
5. Display both CSVs using Gradio interface (similar to filtered_jobs.ipynb)
6. Preserve original_index in filtered output

## Architecture Design

### 1. Data Flow

```
1. Fetch CSV from GitHub (same as filtered_jobs.ipynb)
   → Save: jobs/data-science-original-{date}.csv
2. Load into DataFrame with original_index
3. For each unique title:
   → Call role_classifier agent via Runner.run()
   → Classify as "ML Engineer", "AI Engineer", or "Other"
4. Filter rows where agent_label in ["ML Engineer", "AI Engineer"]
5. Save: jobs/data-science-filtered-ml-{date}.csv
6. Display both CSVs in Gradio interface
```

### 2. Agent Implementation Pattern

Based on provided example:
```python
from agents import Agent, Runner, trace

role_classifier = Agent(
    name="role_classifier",
    instructions="Classify the job title as 'ML Engineer', 'AI Engineer', or 'Other'",
)

with trace("JobRoleClassifier"):
    result = await Runner.run(role_classifier, f"Title: {job_title}")
    label = result.final_output
```

**Note:** Handle async/sync Runner.run() appropriately

### 3. Notebook Structure

#### Cell 1: Markdown Header
- Title: "Agent-Based ML/AI Engineer Filter"
- Description: Alternative to filtered_jobs.ipynb using OpenAI Agents
- Source dataset citation

#### Cell 2: Imports & Configuration
- `from agents import Agent, Runner, trace`
- `from agents import InputGuardrail` (optional, if guardrails needed)
- pandas, pathlib, datetime, re (for date parsing only)
- gradio (for display)
- Environment variables
- Path configuration
- Date format: `{Mon-DD-YYYY}`
- Output paths:
  - Original: `jobs/data-science-original-{date}.csv`
  - Filtered: `jobs/data-science-filtered-ml-{date}.csv`

#### Cell 3: Fetch & Save Original CSV
- Fetch from GitHub: `https://raw.githubusercontent.com/mluggy/techmap/refs/heads/main/jobs/data-science.csv`
- Save untouched snapshot: `jobs/data-science-original-{date}.csv`
- Create DataFrame with original_index preservation
- Display sample rows

#### Cell 4: Agent Setup
```python
role_classifier = Agent(
    name="role_classifier",
    instructions=(
        "You are an expert technical recruiter. "
        "Classify the given job title strictly as one of: "
        "'ML Engineer', 'AI Engineer', or 'Other'. "
        "Respond with exactly one of these labels and nothing else."
    ),
    # Optional: input_guardrails=[...]
)
```

#### Cell 5: Classification Function
```python
_cache = {}

async def classify_title(title: str) -> Optional[str]:
    key = title.strip()
    if not key:
        return None
    if key in _cache:
        return _cache[key]
    
    try:
        with trace("JobRoleClassifier"):
            result = await Runner.run(role_classifier, f"Title: {key}")
            label = result.final_output.strip()
        
        if label not in {"ML Engineer", "AI Engineer", "Other"}:
            label = "Other"
        
        _cache[key] = label if label != "Other" else None
        return _cache[key]
    except Exception as e:
        print(f"Agent error for '{key}': {e}")
        return None
```

**Note:** Handle async/await or sync Runner.run() based on SDK version

#### Cell 6: Batch Classification
- Extract unique titles (deduplication)
- Classify each unique title
- Map labels back to all rows
- Add `agent_label` column
- Progress tracking with tqdm

#### Cell 7: Filter & Save
- Filter: `agent_label in ["ML Engineer", "AI Engineer"]`
- Set `original_index` as DataFrame index
- Save: `jobs/data-science-filtered-ml-{date}.csv`
- Display summary stats

#### Cell 8: Gradio Display Interface
Similar to filtered_jobs.ipynb cell structure:
- Load latest original and filtered-ml CSVs
- Display both as tables
- Show file paths
- Optional: Refresh button
- Optional: Download links

### 4. File Naming Convention

**Input:**
- GitHub CSV: `data-science.csv`

**Output:**
- Original snapshot: `jobs/data-science-original-Oct-30-2025.csv`
- Filtered (agent-based): `jobs/data-science-filtered-ml-Oct-30-2025.csv`

**Note:** The `-ml` suffix distinguishes from regex-filtered output

### 5. Agent Instructions Design

**Version 1: Simple (Recommended Start)**
```
"You are an expert technical recruiter. Classify the given job title strictly as one of: 
'ML Engineer', 'AI Engineer', or 'Other'. Respond with exactly one of these labels and nothing else."
```

**Version 2: Detailed (If classification issues)**
```
"You are an expert technical recruiter specializing in AI/ML engineering roles.

Analyze the job title and classify it into one of three categories:

- 'ML Engineer': Roles focused on machine learning engineering, including:
  * Machine Learning Engineer
  * ML Engineer
  * ML Systems Engineer
  * Roles involving ML model development, training, deployment

- 'AI Engineer': Roles focused on artificial intelligence engineering, including:
  * AI Engineer
  * Artificial Intelligence Engineer
  * AI Systems Engineer
  * Roles involving AI application development, AI systems

- 'Other': All other roles not fitting the above categories.

Respond with exactly one label: 'ML Engineer', 'AI Engineer', or 'Other'."
```

### 6. Gradio Interface Design

**Layout:**
```
┌─────────────────────────────────────┐
│  Agent-Based ML/AI Filter Results   │
├─────────────────────────────────────┤
│ Original CSV Path: [display]        │
│ Filtered ML CSV Path: [display]     │
├─────────────────────────────────────┤
│  Original (preview)                 │
│  [DataFrame table]                  │
├─────────────────────────────────────┤
│  Filtered ML (preview)              │
│  [DataFrame table]                  │
└─────────────────────────────────────┘
```

**Functionality:**
- Auto-load latest files on cell execution
- Display file paths
- Show preview tables (first N rows)
- Similar styling to filtered_jobs.ipynb viewer

### 7. Key Implementation Details

#### Async vs Sync Handling
- Check if Runner.run() is async or sync
- If async: use `asyncio.run()` or `await` in async function
- If sync: call directly

#### Error Handling
- Try/except around agent calls
- Log title and error for debugging
- Return None on failure (excluded from filter)
- Continue processing other titles

#### Caching Strategy
- In-memory dict cache
- Cache persists during notebook session
- Key: normalized title string
- Value: label or None

#### Deduplication
- Extract unique titles before classification
- Classify each unique title once
- Map labels back to full dataset
- Significant cost/time savings

#### Cost Control
- Environment variable: `MAX_ROWS` (default: None = all rows)
- Environment variable: `DRY_RUN=true` (skip agent calls, return None)
- Progress bar to monitor progress

### 8. Comparison Table

| Feature | filtered_jobs.ipynb | Agent Filter Notebook |
|---------|---------------------|----------------------|
| Source | GitHub CSV | GitHub CSV (same) |
| Original Save | ✅ `-original-{date}.csv` | ✅ `-original-{date}.csv` |
| Filter Method | Regex patterns | OpenAI Agents SDK |
| Filtered Output | `-filtered-{date}.csv` | `-filtered-ml-{date}.csv` |
| Classification | Pattern matching | Agent reasoning |
| Speed | Fast | Slower (API calls) |
| Cost | Free | API costs |
| Accuracy | Exact matches | Contextual understanding |
| Display | Gradio viewer | Gradio viewer (same) |

### 9. Testing Strategy

**Phase 1: Small Test**
- Set MAX_ROWS=10
- Test agent classification
- Verify output format
- Check file naming

**Phase 2: Comparison**
- Run both notebooks on same date
- Compare results
- Analyze differences
- Validate agent decisions

**Phase 3: Full Run**
- Process all rows
- Monitor costs
- Verify Gradio display
- Check file outputs

### 10. Dependencies

```python
from agents import Agent, Runner, trace
import pandas as pd
import gradio as gr
from pathlib import Path
from datetime import datetime
import asyncio  # if Runner.run() is async
from tqdm.auto import tqdm
```

### 11. Example Code Structure (Pseudocode)

```python
# Cell 2: Setup
JOBS_DIR = Path("jobs")
DATE_STR = datetime.now().strftime("%b-%d-%Y")
ORIGINAL_PATH = JOBS_DIR / f"data-science-original-{DATE_STR}.csv"
FILTERED_PATH = JOBS_DIR / f"data-science-filtered-ml-{DATE_STR}.csv"

# Cell 4: Agent
role_classifier = Agent(
    name="role_classifier",
    instructions="Classify job title as 'ML Engineer', 'AI Engineer', or 'Other'",
)

# Cell 5: Classify
async def classify_title(title: str):
    with trace("JobRoleClassifier"):
        result = await Runner.run(role_classifier, f"Title: {title}")
        return result.final_output.strip()

# Cell 6: Batch Process
unique_titles = df["title"].unique()
labels = {}
for title in tqdm(unique_titles):
    labels[title] = await classify_title(title)

# Cell 7: Filter & Save
df["agent_label"] = df["title"].map(labels)
df_filtered = df[df["agent_label"].isin(["ML Engineer", "AI Engineer"])]
df_filtered.to_csv(FILTERED_PATH, index=True, index_label="original_index")

# Cell 8: Gradio
def display_results():
    orig_df = pd.read_csv(ORIGINAL_PATH)
    filt_df = pd.read_csv(FILTERED_PATH)
    return orig_df.head(50), filt_df.head(50)

gr.Interface(
    fn=display_results,
    outputs=[
        gr.Dataframe(label="Original"),
        gr.Dataframe(label="Filtered ML")
    ]
).launch()
```

## Implementation Checklist

- [ ] Create notebook: `agent_filter_jobs.ipynb`
- [ ] Setup imports (agents SDK, pandas, gradio)
- [ ] Fetch CSV from GitHub
- [ ] Save original snapshot with date suffix
- [ ] Create role_classifier agent
- [ ] Implement async classification function
- [ ] Add caching and deduplication
- [ ] Batch classify titles
- [ ] Filter to ML/AI Engineer roles
- [ ] Save filtered CSV with `-filtered-ml-{date}.csv` suffix
- [ ] Preserve original_index in output
- [ ] Create Gradio display interface
- [ ] Test with small dataset
- [ ] Validate file naming
- [ ] Compare with regex-based results
- [ ] Document usage

## Success Criteria

✅ Reads same CSV source as filtered_jobs.ipynb
✅ Uses OpenAI Agents SDK (NO regex for filtering)
✅ Saves filtered CSV with `-filtered-ml-{date}` suffix
✅ Preserves original_index
✅ Displays both CSVs in Gradio interface
✅ Alternative implementation to filtered_jobs.ipynb

---

**Ready for Implementation**: This design creates a direct alternative to filtered_jobs.ipynb using OpenAI Agents SDK for intelligent classification instead of regex patterns.
