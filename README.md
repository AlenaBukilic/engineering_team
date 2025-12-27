# Engineering Team Crew

A multi-agent AI system built with [crewAI](https://crewai.com) that automatically generates complete Python applications from high-level requirements. The crew consists of four specialized AI agents working together to design, implement, test, and create a user interface for Python modules.

## Overview

This project demonstrates a collaborative AI engineering workflow where different agents take on specialized roles:

- **Engineering Lead**: Creates detailed design documents
- **Backend Engineer**: Implements the Python module
- **Frontend Engineer**: Builds a Gradio UI for demonstration
- **Test Engineer**: Writes comprehensive unit tests

The agents work sequentially, with each agent building upon the previous agent's output to create a complete, tested, and demo-ready application.

## Features

- **Automated Design Generation**: AI-powered design documents with detailed class and method specifications
- **Code Implementation**: Self-contained Python modules ready for use
- **UI Generation**: Simple Gradio interfaces for backend demonstration
- **Test Coverage**: Comprehensive unit tests for the implemented code
- **Sequential Workflow**: Agents collaborate in a structured, sequential process

## Installation

### Prerequisites

- Python >=3.10 and <3.14
- [UV](https://docs.astral.sh/uv/) package manager (recommended)

### Setup

1. Install UV (if not already installed):
```bash
pip install uv
```

2. Install dependencies:
```bash
cd engineering_team
crewai install
```

Or using UV directly:
```bash
cd engineering_team
uv sync
```

### Environment Variables

Create a `.env` file in the project root with your API keys:

```bash
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

**Note**: The Engineering Lead uses GPT-4o, while the other agents use Claude Sonnet 4.5, so both API keys are required.

## Project Structure

```
engineering_team/
├── src/
│   └── engineering_team/
│       ├── config/
│       │   ├── agents.yaml      # Agent definitions and roles
│       │   └── tasks.yaml       # Task definitions and workflow
│       ├── crew.py              # Crew class with agent and task definitions
│       ├── main.py              # Entry point and inputs
│       └── tools/
│           └── custom_tool.py   # Custom tools (template)
├── output/                      # Generated files (designs, code, tests, UI)
├── knowledge/                   # Knowledge base files
├── pyproject.toml              # Project configuration and dependencies
└── README.md                   # This file
```

## Usage

### Running the Crew

From the `engineering_team` directory:

```bash
crewai run
```

This will execute the full workflow:
1. Generate a design document
2. Implement the backend code
3. Create a Gradio UI
4. Write unit tests

All output files are saved in the `output/` directory.

### Customizing Requirements

Edit `src/engineering_team/main.py` to change the requirements, module name, or class name:

```python
requirements = """
Your requirements here...
"""

module_name = "your_module.py"
class_name = "YourClass"
```

The crew will generate code based on these inputs.

## Agent Roles

### Engineering Lead
- **Model**: GPT-4o
- **Role**: Creates detailed design documents with class and method specifications
- **Output**: Markdown design document (`{module_name}_design.md`)

### Backend Engineer
- **Model**: Anthropic Claude Sonnet 4.5
- **Role**: Implements the Python module based on the design
- **Features**: Code execution enabled with safety constraints
- **Output**: Python module file (`{module_name}`)

### Frontend Engineer
- **Model**: Anthropic Claude Sonnet 4.5
- **Role**: Creates a simple Gradio UI to demonstrate the backend
- **Output**: `app.py` with a complete Gradio interface

### Test Engineer
- **Model**: Anthropic Claude Sonnet 4.5
- **Role**: Writes comprehensive unit tests
- **Features**: Code execution enabled with safety constraints
- **Output**: Test file (`test_{module_name}`)

## Workflow

The crew executes tasks in sequential order:

1. **Design Task** → Creates detailed design document
2. **Code Task** → Implements backend (uses design as context)
3. **Frontend Task** → Creates UI (uses code as context)
4. **Test Task** → Writes tests (uses code as context)

Each task has access to previous outputs through the context mechanism.

## Configuration

### Agents

Modify `src/engineering_team/config/agents.yaml` to:
- Change agent roles, goals, and backstories
- Switch LLM models
- Adjust agent behavior

### Tasks

Modify `src/engineering_team/config/tasks.yaml` to:
- Change task descriptions
- Modify expected outputs
- Adjust task dependencies and context
- Change output file locations

### Crew Settings

Edit `src/engineering_team/crew.py` to:
- Add custom tools to agents
- Modify agent configurations (verbose mode, code execution, etc.)
- Change the crew process (sequential, hierarchical, etc.)

## Example Output

After running, the `output/` directory will contain:

- `{module_name}_design.md`: Detailed design document
- `{module_name}`: Implemented Python module
- `app.py`: Gradio UI application
- `test_{module_name}`: Unit test suite

You can run the generated code directly from the `output/` directory.

## Dependencies

- `crewai[tools]==1.7.2`: Core crewAI framework with tools support
- `anthropic`: Anthropic API client for Claude models
- `gradio>=5.5.0`: For UI generation

## Troubleshooting

### Missing API Keys
Ensure both `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` are set in your `.env` file.

### Module Not Found Errors
Run `uv sync` or `crewai install` to ensure all dependencies are installed.

### Code Execution Errors
The backend and test engineers have code execution enabled with safety constraints. Ensure the execution environment is properly configured.

## Support

For more information about crewAI:
- [Documentation](https://docs.crewai.com)
- [GitHub Repository](https://github.com/joaomdmoura/crewai)
- [Discord Community](https://discord.com/invite/X4JWnZnxPb)

## License

This project uses crewAI and is subject to the crewAI license terms.

