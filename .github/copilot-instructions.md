# QuantEcon .github Repository

QuantEcon .github repository contains organization-level templates, environment configurations, and CI workflows for building QuantEcon's educational materials using Jupyter Book. This repository primarily supports building and testing lecture repositories across multiple platforms.

**ALWAYS follow these instructions first and only fallback to additional search and context gathering if the information in these instructions is incomplete or found to be in error.**

## Working Effectively

### Environment Setup
- Install conda/miniconda if not available: `conda --version`
- **Environment Creation**: `conda env create -f environment.yml` -- takes 15 minutes. NEVER CANCEL. Set timeout to 30+ minutes.
- **Note**: Environment creation may fail due to network timeouts during pip package installation. If this happens, the CI environment typically has packages pre-installed.

**Alternative: Use existing pre-installed environment (CI environments)**:
- **Activate environment**: `eval "$(conda shell.bash hook)" && conda activate quantecon`
- **Verify installation**: `jupyter-book --version` should show Jupyter Book version information

### Building Lecture Repositories
- **ALWAYS** activate the quantecon environment first: `eval "$(conda shell.bash hook)" && conda activate quantecon`
- **Clone lecture repository**: `git clone https://github.com/quantecon/lecture-python-programming.myst`
- **Build lectures**: `cd lecture-python-programming.myst && jb build lectures -W --keep-going` -- takes 4 minutes. NEVER CANCEL. Set timeout to 15+ minutes.
- **Alternative lecture repositories for testing**:
  - `https://github.com/quantecon/lecture-python.myst`
  - `https://github.com/quantecon/lecture-python-advanced.myst` 
  - `https://github.com/quantecon/python-lecture-sandpit.myst`

### Testing environment.yml
- **CI**: `.github/workflows/test-environment.yml` runs on Linux, macOS and Windows for every pull request that changes `environment.yml` or `tests/`, on pushes to `main` that do, and on demand; `test-environment-weekly.yml` also runs it every Sunday at 22:00 UTC. It creates the environment, runs `tests/check_imports.py`, and builds the one-page book in `tests/smoke` with `-W --keep-going`.
- **Run the same checks locally**, after creating the environment:
  ```bash
  eval "$(conda shell.bash hook)" && conda activate quantecon
  python tests/check_imports.py
  jb build tests/smoke -W --keep-going
  ```
- Full lecture builds are tested by each lecture repository's own CI.

## Validation

- **Always test environment setup** before making changes to environment.yml:
  1. Create test environment with your changes
  2. Activate environment and verify `jupyter-book --version` works
  3. Run `python tests/check_imports.py` and `jb build tests/smoke -W --keep-going`
  4. To go further, clone and build a lecture repository, as below
- **Build validation scenario**: After any changes, always test building `lecture-python-programming.myst` as it represents the standard workflow
- **Expected warnings**: Builds typically complete with warnings (exit code 1) - this is normal. Check for actual HTML output in `_build/html/` directory
- **Manual verification steps**:
  1. Verify HTML files are generated: `ls -la lectures/_build/html/*.html`
  2. Check for key files: `intro.html`, main lecture files, and `_static/` directory
  3. Verify build reports: `ls -la lectures/_build/html/reports/`

## Critical Timing Information

- **Environment Creation**: 15 minutes -- NEVER CANCEL. Allow 30+ minute timeout.
- **Single Lecture Build**: 4 minutes -- NEVER CANCEL. Allow 15+ minute timeout.
- **Full CI Workflow**: 25+ minutes total -- NEVER CANCEL. Allow 45+ minute timeout.
- **Large Package Downloads**: The anaconda package is very large (~280MB). Network speed affects timing.

## Known Issues and Workarounds

- **Network timeouts during environment creation**: The `conda env create` command may fail with pip timeout errors when downloading packages from PyPI. This is common in CI environments with network restrictions. Use the pre-installed environment when available.
- **Build warnings**: Jupyter Book builds typically show warnings and return exit code 1, but still produce valid output. Check `_build/html/` for actual results.
- **Network dependencies**: Some builds may fail to fetch external inventories (e.g., jax.quantecon.org) due to network restrictions - this is expected and doesn't prevent successful builds.
- **Conda base environment warnings**: conda often shows warnings about newer versions available - these can be ignored.

## Repository Structure

### Key Files
- `environment.yml`: Main conda environment specification
- `.github/workflows/test-environment.yml`: CI workflow that tests `environment.yml` on Linux, macOS and Windows
- `tests/check_imports.py`: imports the packages the lectures build with
- `tests/smoke/`: a one-page Jupyter Book that the workflow builds with the environment
- `.github/dependabot.yml`: Dependabot configuration for GitHub Actions updates  
- `FUNDING.yml`: Sponsorship configuration
- `lectures/README.md`: Template for lecture repository README files

### GitHub Actions Workflows
- **test-environment.yml**: one job each on Ubuntu, macOS and Windows; runs on pull requests and pushes to `main` that change `environment.yml` or `tests/`, and on demand
- **test-environment-weekly.yml**: calls `test-environment.yml` every Sunday. It is separate because GitHub disables a scheduled workflow after 60 days without repository activity; that pauses only the weekly run

## Common Commands Reference

```bash
# Environment setup
conda env create -f environment.yml

# Environment setup (Alternative: Use existing environment in CI)
eval "$(conda shell.bash hook)" && conda activate quantecon

# Quick validation
jupyter-book --version
which jupyter-book

# Single repository test
git clone https://github.com/quantecon/lecture-python-programming.myst
cd lecture-python-programming.myst
jb build lectures -W --keep-going

# Check build results
ls -la lectures/_build/html/
ls -la lectures/_build/html/reports/

# Clean up
cd .. && rm -rf lecture-python-programming.myst
```

### Expected Command Output

#### conda env create -f environment.yml
```
# Takes ~15 minutes, downloads ~280MB of packages
# Shows package resolution, downloading, and installation progress
# Ends with: "done" and activation instructions
```

#### jupyter-book --version
```
# Shows current Jupyter Book version and dependencies
# Example output format:
# Jupyter Book      : 1.0.x.postX
# External ToC      : X.X.X
# MyST-Parser       : X.X.X
# MyST-NB           : X.X.X
# Sphinx Book Theme : X.X.X
# Jupyter-Cache     : X.X.X
# NbClient          : X.X.X
```

#### jb build lectures -W --keep-going
```
# Takes ~4 minutes
# Shows Jupyter-Book and Sphinx build progress
# Typically ends with "build finished with problems, X warnings"
# Exit code 1 is normal - check _build/html/ for actual output
```