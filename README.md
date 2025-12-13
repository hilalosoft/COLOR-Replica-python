
# COLOR Replication Artifact (Synthetic Demo)

This artifact provides **synthetic demo pages** and **Robot Framework tests** to replicate
the behavior of a COLOR-style locator repair in a **privacy-sensitive** setting.
It mirrors typical breakages we observed. This provided replication is intended only for reproducablity, the data is all synthetic but the codes and the repair technique is the same one used on the live systems.


# Locator Repair Demo (Robot Framework + Selenium)
This repository demonstrates how to:
1. Serve **baseline** demo pages (`v1`) and **changed** pages (`v2`) via a local HTTP server.
2. Run **Robot Framework** tests against both, producing two reports:
   - `reports/baseline_output.xml` (v1)
   - `reports/changed_output.xml` (v2)
3. Optionally initialize a database via `create_db.py` before running tests and if it exists this step is skipped.

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+** (recommended)
- **Google Chrome** installed
- **ChromeDriver**  
  - Either install it manually to your `PATH`.
- **bash** (on Windows, use Git Bash or WSL; PowerShell can work but the script uses `pushd/popd`)

### 1) Clone & set up environment
```bash
git clone https://github.com/hilalosoft/COLOR-Replica-python
cd COLOR-Replica-python

# (Optional but recommended) create a virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows (Git Bash): source .venv/Scripts/activate

# Install dependencies
pip install -r requirements.txt

# run the bash script
./run.sh

## License
This artifact is released under the MIT license (feel free to adapt in your replication package).
