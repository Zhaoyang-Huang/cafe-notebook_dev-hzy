# Cafe development notebooks — hzy

Personal development experiments for [Cafe](https://github.com/cafe-release/cafe-release).
These notebooks are small working records, not maintained end-user tutorials.

## Workspace

Clone this repository into `notebook_dev/hzy` inside a Cafe checkout:

```bash
git clone https://github.com/cafe-release/cafe-release.git
cd cafe-release
git clone https://github.com/Zhaoyang-Huang/cafe-notebook_dev-hzy.git notebook_dev/hzy
conda activate cafe
pip install -e .
```

Run notebooks with `notebook_dev/hzy` as the working directory to retain the
existing relative paths. Individual experiments may require their own method
environments, external datasets or local services; this repository does not
bundle them or guarantee every historical experiment will run unchanged.

## Separate commits

```bash
# Notebook changes
git -C notebook_dev/hzy status
git -C notebook_dev/hzy add path/to/notebook.ipynb
git -C notebook_dev/hzy commit -m "Record experiment"
git -C notebook_dev/hzy push

# Cafe implementation changes
git status
```

Keep datasets, runtime caches and generated output local. Do not add credentials
or sensitive data, including notebook cell outputs. Stable examples and public
tutorials should be maintained in Cafe's documentation, not this repository.

The initial import is a current-file snapshot. Earlier notebook revisions remain
in Cafe's original Git history; that history was not copied into this repository.
