# nanoGPT Setup Guide for Windows with NVIDIA GTX 1080

This guide will walk you through setting up nanoGPT on Windows with an NVIDIA GTX 1080 GPU using Python's virtual environment (venv).

## Prerequisites

- **Windows 10 or Windows 11**
- **Python 3.8 or higher** (check with `python --version`)
- **NVIDIA GTX 1080 GPU** (or similar NVIDIA GPU with CUDA capability)
- **NVIDIA Driver** (latest version recommended)
- **Git** (for cloning the repository)

### Install NVIDIA Driver

1. Download from [NVIDIA Driver Downloads](https://www.nvidia.com/Download/driverDetails.aspx)
2. Select your GPU model (GeForce GTX 1080) and Windows version
3. Install and restart your computer

Verify driver installation:
```cmd
nvidia-smi
```

## Step 1: Clone or Navigate to the Repository

If you haven't already, clone the repository:

```cmd
git clone https://github.com/karpathy/nanoGPT
cd nanoGPT
```

Or navigate to your existing project directory:

```cmd
cd C:\Users\YourUsername\Documents\nanoGPT
```

## Step 2: Create a Python Virtual Environment

Create a virtual environment named `venv`:

```cmd
python -m venv venv
```

This creates an isolated Python environment in the `venv` directory.

## Step 3: Activate the Virtual Environment

Activate the virtual environment on Windows:

```cmd
venv\Scripts\activate
```

You should see `(venv)` appear at the beginning of your command prompt, indicating the virtual environment is active.

**Note:** If you're using PowerShell, you might need to run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate with:
```powershell
venv\Scripts\Activate.ps1
```

## Step 4: Install CUDA and cuDNN (Optional but Recommended)

For optimal GPU performance with GTX 1080, install CUDA Toolkit and cuDNN:

### Install CUDA Toolkit 12.1

1. Download from [NVIDIA CUDA Toolkit Archive](https://developer.nvidia.com/cuda-toolkit-archive)
2. Select **CUDA Toolkit 12.1** → Windows → x86_64 → Your Windows version
3. Download and run the installer
4. Follow the installation wizard (keep default settings)

Verify CUDA installation:
```cmd
nvcc --version
```

### Install cuDNN

1. Download from [NVIDIA cuDNN](https://developer.nvidia.com/cudnn) (requires free account)
2. Select cuDNN for CUDA 12.1
3. Extract and copy files to your CUDA installation directory (typically `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.1`)

**Note:** PyTorch can work without manually installing CUDA/cuDNN, but installing them can improve performance.

## Step 5: Upgrade pip and Install Dependencies

First, upgrade `pip` to the latest version:

```cmd
pip install --upgrade pip
```

Then install PyTorch with GPU support for Windows:

```cmd
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

Then install the remaining dependencies:

```cmd
pip install numpy datasets tiktoken wandb tqdm
```

### Required Dependencies List:

- **pytorch (torch)**: Deep learning framework with CUDA support
- **torchvision & torchaudio**: PyTorch vision and audio utilities
- **numpy**: Numerical computing library
- **datasets**: Hugging Face datasets library (for downloading/preprocessing OpenWebText)
- **tiktoken**: OpenAI's fast BPE tokenizer
- **wandb**: Weights & Biases for optional training logging
- **tqdm**: Progress bar library

### Optional Dependencies:

If you want to **fine-tune pretrained GPT-2 models** or **load existing checkpoints**, install:

```cmd
pip install transformers
```

- **transformers**: Hugging Face transformers library (only needed for loading/fine-tuning pretrained models)

### GTX 1080 Specific Note:

The GTX 1080 has 8GB VRAM and supports CUDA compute capability 6.1. PyTorch automatically detects and optimizes for your GPU. The command above installs PyTorch built for CUDA 12.1.

## Step 6: Verify Installation

Verify that PyTorch detects your GPU:

```cmd
python -c "import torch; print(f'PyTorch version: {torch.__version__}'); print(f'CUDA available: {torch.cuda.is_available()}'); print(f'GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else \"None\"}')"
```

You should see output like:
```
PyTorch version: 2.x.x
CUDA available: True
GPU: NVIDIA GeForce GTX 1080
```

Also verify other libraries:
```cmd
python -c "import numpy; print(f'NumPy version: {numpy.__version__}')"
```

## Step 7: Prepare Data (Quick Start with Shakespeare)

To get started quickly with character-level GPT training on Shakespeare's works:

```cmd
python data/shakespeare_char/prepare.py
```

This downloads and preprocesses the Shakespeare dataset into binary files.

## Step 8: Train Your First Model

With your GTX 1080 (8GB VRAM), use these optimized settings:

### Quick Test Run (Small Model)
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --eval_iters=100 --log_interval=10 --block_size=256 --batch_size=32 --n_layer=6 --n_head=6 --n_embd=384 --max_iters=5000 --dropout=0.1
```

### Larger Model (Better Results)
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --eval_iters=200 --log_interval=50 --block_size=256 --batch_size=64 --n_layer=8 --n_head=8 --n_embd=512 --max_iters=10000 --dropout=0.1
```

### Memory Issues? Try This:
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --batch_size=32 --n_layer=6 --n_head=6 --n_embd=384
```

### With Weights & Biases Logging (Optional)
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --wandb_log
```

## Step 9: Generate Samples

After training completes, generate text samples:

```cmd
python sample.py --out_dir=out-shakespeare-char --device=cuda --num_samples=5
```

## Training with Custom Text Data

You can train on any text file instead of Shakespeare. Here's how:

### Step 9a: Prepare Your Custom Text Data

1. Create a folder for your dataset:
```cmd
mkdir data/custom_data
```

2. Place your text file in this folder. For example, `data/custom_data/input.txt`

3. Run the preparation script:
```cmd
cd data/custom_data
python prepare.py
cd ../..
```

### Step 9b: Create a Custom Config File

Create `config/train_custom.py`:

```python
# Custom training config
out_dir = 'out-custom'
eval_interval = 250
log_interval = 10
eval_iters = 200
always_save_checkpoint = False

batch_size = 64
block_size = 256
n_layer = 8
n_head = 8
n_embd = 512
dropout = 0.1

learning_rate = 1e-3
max_iters = 5000
lr_decay_iters = 5000
min_lr = 1e-4
warmup_iters = 0

dataset = 'custom_data'  # Point to your custom data
```

### Step 9c: Train on Your Custom Data

```cmd
python train.py config/train_custom.py --device=cuda --compile=False
```

### Step 9d: Generate Samples from Custom Model

```cmd
python sample.py --out_dir=out-custom --device=cuda --num_samples=5
```

### Tips for Custom Data:

- **Text file size**: Works best with files from 1MB to several GB
- **Encoding**: Make sure your text file is UTF-8 encoded
- **Data quality**: Larger, higher-quality datasets produce better models
- **Hyperparameters**: Adjust `block_size`, `batch_size`, `n_layer`, and `max_iters` based on your data size and GPU memory

## Step 10: Deactivate the Virtual Environment

When you're done working, deactivate the virtual environment:

```cmd
deactivate
```

Your command prompt will return to normal without the `(venv)` prefix.

## Tips for GTX 1080 Optimization

### Memory Management
- **GTX 1080 has 8GB VRAM**
- Start with `batch_size=32` and increase if you have headroom
- Use `batch_size=64` for better throughput
- Monitor GPU memory with `nvidia-smi` (run in a separate terminal)

### Performance Tuning
1. **Enable cuDNN auto-tuner:** PyTorch automatically optimizes CUDA kernels
2. **Use fp16 (Mixed Precision):** Can reduce memory and speed up training
3. **Increase gradient accumulation steps** if you need larger effective batch sizes

### Monitor Training
Open another command prompt (keep the first one running training) and run:
```cmd
nvidia-smi -l 1
```

This shows GPU usage, memory, and temperature every second.

## Troubleshooting

### "CUDA out of memory" Error
- Reduce `batch_size`: `--batch_size=16` or lower
- Reduce model size: `--n_layer=4 --n_embd=256`
- Reduce block size: `--block_size=128`

### "RuntimeError: CUDA is not available"
- Verify NVIDIA driver: `nvidia-smi`
- Check PyTorch CUDA version matches your CUDA installation
- Try reinstalling PyTorch: `pip install --upgrade --force-reinstall torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121`

### "ModuleNotFoundError: No module named 'torch'"
- Make sure your virtual environment is activated: `venv\Scripts\activate`
- Reinstall dependencies: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121 numpy datasets tiktoken wandb tqdm`

### PowerShell Execution Policy Error
- Run: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Then activate: `venv\Scripts\Activate.ps1`

### GPU Shows 0MB Usage
- Verify activation command output shows `(venv)` prefix
- Check device with: `python -c "import torch; print(torch.cuda.is_available())"`
- Make sure `--device=cuda` is in your training command

## Re-activating the Environment

Every time you open a new command prompt, remember to activate the virtual environment:

```cmd
venv\Scripts\activate
```

Or in PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

## Recommended Training Strategies for GTX 1080

### Strategy 1: Quick Experimentation (10 mins)
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --max_iters=1000 --batch_size=32
```

### Strategy 2: Good Results (1-2 hours)
```cmd
python train.py config/train_shakespeare_char.py --device=cuda --compile=False --max_iters=10000 --batch_size=64 --n_layer=8 --n_head=8 --n_embd=512
```

### Strategy 3: OpenWebText (Overnight Training)
```cmd
python data/openwebtext/prepare.py
python train.py config/train_gpt2.py --device=cuda --compile=False --batch_size=64 --block_size=256
```

## Next Steps

- Check out the main [README.md](README.md) for more detailed documentation
- Explore the config files in `config/` for different training scenarios
- Fine-tune pretrained GPT-2 models (see main README for details)
- Experiment with larger datasets using OpenWebText

## Additional Resources

- [PyTorch Installation Guide](https://pytorch.org/get-started/locally/)
- [CUDA Documentation](https://docs.nvidia.com/cuda/)
- [nanoGPT Repository](https://github.com/karpathy/nanoGPT)
- [Python Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)
- [NVIDIA GPU Compute Capability](https://developer.nvidia.com/cuda-gpus)

Happy training! 🚀
