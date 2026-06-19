# CI/CD Workflow Testing
Attempt 2
This repository is set up to test the **AI-Powered CI/CD Build Assistant** GitHub Action.

## Project Structure

- `math_utils.py`: Contains simple math utilities.
- `test_math_utils.py`: Contains pytest test cases (one of which is intentionally set to fail).
- `.github/workflows/ci.yml`: The main CI workflow that runs tests and invokes the AI Build Assistant on failure.
- `.github/workflows/retry.yml`: The workflow that automatically retries the failed builds up to 3 times.

## How to Test the Assistant

1. Ensure the following secrets are configured in repository **Settings** -> **Secrets and variables** -> **Actions**:
   - `GEMINI_API_KEY`: Your Gemini API key from Google AI Studio.
   - `PAT_TOKEN`: Your Fine-grained Personal Access Token with read/write access to actions.
2. Push your commits to GitHub. Since `test_divide_by_zero` is set to fail, it will trigger the AI Build Assistant.
3. If this was triggered from a Pull Request, the assistant will automatically diagnose the build failure and post the fix suggestion directly as a PR comment!
