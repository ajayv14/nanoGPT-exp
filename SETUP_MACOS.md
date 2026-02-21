# nanoGPT Setup Guide for macOS

This guide will walk you through setting up nanoGPT on your Apple MacBook Pro using Python's virtual environment (venv).

## Prerequisites

- **macOS** (Intel or Apple Silicon)
- **Python 3.8 or higher** (check with `python3 --version`)
- **Homebrew** (optional, but recommended for package management)

If you don't have Python 3 installed, install it via Homebrew:

```bash
brew install python3
```

## Step 1: Clone or Navigate to the Repository

If you haven't already, clone the repository:

```bash
git clone https://github.com/karpathy/nanoGPT
cd nanoGPT
```

Or navigate to your existing project directory:

```bash
cd /Users/ajay/Workspace/nanoGPT
```

## Step 2: Create a Python Virtual Environment

Create a virtual environment named `venv`:

```bash
python3 -m venv llm_venv
```

This creates a isolated Python environment in the `venv` directory.

## Step 3: Activate the Virtual Environment

Activate the virtual environment:

```bash
source llm_venv/bin/activate
```

You should see `(venv)` appear at the beginning of your terminal prompt, indicating the virtual environment is active.

## Step 4: Upgrade pip and Install Dependencies

First, upgrade `pip` to the latest version:

```bash
pip install --upgrade pip
```

Then install all required dependencies:

```bash
pip install torch numpy datasets tiktoken wandb tqdm
```

### Required Dependencies:

- **pytorch (torch)**: Deep learning framework
- **numpy**: Numerical computing library
- **datasets**: Hugging Face datasets library (for downloading/preprocessing OpenWebText)
- **tiktoken**: OpenAI's fast BPE tokenizer
- **wandb**: Weights & Biases for optional training logging
- **tqdm**: Progress bar library

### Optional Dependencies:

If you want to **fine-tune pretrained GPT-2 models** or **load existing checkpoints**, install:

```bash
pip install transformers
```

- **transformers**: Hugging Face transformers library (only needed for loading/fine-tuning pretrained models)

### macOS-Specific Note:

For the best performance on Apple Silicon (M1/M2/M3), PyTorch should automatically detect and optimize for your hardware. If you want to explicitly use the newest features, you can install the nightly build:

```bash
pip install --upgrade --pre torch -i https://download.pytorch.org/whl/nightly/cpu
```

## Step 5: Verify Installation

Verify that everything installed correctly:

```bash
python -c "import torch; print(f'PyTorch version: {torch.__version__}')"
python -c "import numpy; print(f'NumPy version: {numpy.__version__}')"
```

## Step 6: Prepare Data (Quick Start with Shakespeare)

To get started quickly with character-level GPT training on Shakespeare's works:

```bash
python data/shakespeare_char/prepare.py
```

This downloads and preprocesses the Shakespeare dataset into binary files.

## Step 7: Train Your First Model

Since you're on a MacBook, use CPU-friendly settings:

```bash
python train.py config/train_shakespeare_char.py --device=cpu --compile=False --eval_iters=20 --log_interval=1 --block_size=64 --batch_size=12 --n_layer=4 --n_head=4 --n_embd=128 --max_iters=2000 --lr_decay_iters=2000 --dropout=0.0
```

Or if you have an external GPU connected, you can use:

```bash
python train.py config/train_shakespeare_char.py
```

## Step 8: Generate Samples

After training completes, generate text samples:

```bash
python sample.py --out_dir=out-shakespeare-char --device=cpu
```

## Training with Custom Text Data

You can train on any text file instead of Shakespeare. Here's how:

### Step 8a: Prepare Your Custom Text Data

1. Create a folder for your dataset:
```bash
mkdir data/custom_data
```

2. Place your text file in this folder. For example, `data/custom_data/input.txt`

3. Run the preparation script:
```bash
cd data/custom_data
python prepare.py
cd ../..
```

### Step 8b: Create a Custom Config File

Create `config/train_custom.py`:

```python
# Custom training config
out_dir = 'out-custom'
eval_interval = 100
log_interval = 10
eval_iters = 20
always_save_checkpoint = False

batch_size = 12
block_size = 64
n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.0

learning_rate = 1e-3
max_iters = 2000
lr_decay_iters = 2000
min_lr = 1e-4
warmup_iters = 0

dataset = 'custom_data'  # Point to your custom data
```

### Step 8c: Train on Your Custom Data

```bash
python train.py config/train_custom.py --device=cpu --compile=False
```

### Step 8d: Generate Samples from Custom Model

```bash
python sample.py --out_dir=out-custom --device=cpu
```

### Tips for Custom Data:

- **Text file size**: Works best with files from 1MB to several GB
- **Encoding**: Make sure your text file is UTF-8 encoded
- **Data quality**: Larger, higher-quality datasets produce better models
- **Hyperparameters**: Adjust `block_size`, `batch_size`, `n_layer`, and `max_iters` based on your data size and hardware

## Deactivating the Virtual Environment

When you're done working, deactivate the virtual environment:

```bash
deactivate
```

Your prompt will return to normal without the `(venv)` prefix.

## Tips and Troubleshooting

### Re-activating the Environment

Every time you open a new terminal, remember to activate the virtual environment:

```bash
source /Users/ajay/Workspace/nanoGPT/venv/bin/activate
```

### Performance Optimization

For better performance on macOS:

1. **Use the latest PyTorch nightly** for optimizations
2. **Set `--compile=False`** when training on CPU (PyTorch 2.0 compile is GPU-optimized)
3. **Reduce `--batch_size`** if you run out of memory
4. **Consider training overnight** for larger models

### Common Issues

**"command not found: python3"**
- Install Python via Homebrew: `brew install python3`

**"ModuleNotFoundError: No module named 'torch'"**
- Make sure your virtual environment is activated: `source venv/bin/activate`
- Reinstall dependencies: `pip install torch numpy datasets tiktoken wandb tqdm`

**Out of Memory Errors**
- Reduce batch size: `--batch_size=8` or lower
- Reduce model size: `--n_layer=3 --n_embd=96`
- Reduce block size: `--block_size=32`

**Very Slow Training**
- This is expected on CPU. Consider using GPU if available
- Reduce `--max_iters` for faster test runs
- Try Apple Silicon optimizations if on M1/M2/M3

## Next Steps

- Check out the main [README.md](README.md) for more detailed documentation
- Explore the config files in `config/` for different training scenarios
- Fine-tune pretrained GPT-2 models (see main README for details)
- Experiment with OpenWebText dataset for larger-scale training

## Additional Resources

- [PyTorch Documentation](https://pytorch.org/docs)
- [nanoGPT Repository](https://github.com/karpathy/nanoGPT)
- [Python Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)

Enjoy training! 🚀
