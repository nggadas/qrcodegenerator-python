# QR Code Generator

This is a simple Python-based QR code generator that allows you to generate QR codes from URLs or text. The generated QR codes are saved as PNG images in a folder named `qrcodes`.

### Features

- Generate QR codes from URLs or any text.
- Save the generated QR code images as PNG files.
- Automatically create a `qrcodes` folder if it doesn't exist.

---

## Prerequisites

Before you start, ensure that you have the following installed:

- **Python 3.x**: Make sure Python is installed on your system.
- **`uv`**: This project uses the `uv` command for running the application and managing dependencies.

---

## Installation

### Step 1: Clone the Repository

Clone the repository or download the Python script to your local machine:

```bash
git clone https://github.com/nggadas/qrcodegenerator-python.git
cd qrcodegenerator-python
```

### Step 2: Install Dependencies

1. **Sync the Project**: Run the following command to install the required dependencies listed in the `uv.lock` file:

   ```bash
   uv sync
   ```

   This will automatically install the necessary packages and dependencies.

---

## Running the Project

### Option 1: Running with `uv` (Recommended)

1. **Sync the Project** (if not already done):

   ```bash
   uv sync
   ```

   This ensures that all required packages are installed, as specified in the `uv.lock` file.

2. **Run the Application**: Start the application by running:

   ```bash
   uv run main.py
   ```

### Option 2: Running Directly with Python

If you prefer to run the script directly without using `uv`, you can execute the Python file using the following command:

```bash
python main.py
```

---

Sure! To run your script directly with Python, you typically need to activate your virtual environment first, if you're using one. This ensures that all dependencies are installed and available. I'll update the **Option 2** section to include the steps for activating your virtual environment.

Here's the updated section:

---

### Option 2: Running Directly with Python

If you prefer to run the script directly without using `uv`, follow these steps:

#### Step 1: Activate the Virtual Environment

1. **For Windows**:
   If you're using `venv` or another virtual environment manager, activate your virtual environment using the following command:

   ```bash
   .\venv\Scripts\activate
   ```

   If you named your virtual environment something other than `venv`, replace `venv` with the actual name of your environment.

2. **For macOS/Linux**:
   On macOS or Linux, activate the virtual environment with:

   ```bash
   source venv/bin/activate
   ```

   Again, if your virtual environment has a different name, replace `venv` with your environment's name.

#### Step 2: Install Dependencies (if not done already)

Once the virtual environment is activated, install the required dependencies by running:

```bash
pip install qrcode[pil]
```

#### Step 3: Run the Script

With the virtual environment activated and dependencies installed, you can run the Python script:

```bash
python main.py
```

---


## How to Use

1. **Launch the Application**: Once the application is running, you will be prompted to input the following:

   - **Link/Text**: Enter the link or text you want to encode into a QR code. Type `quit` to exit the program.
   - **Barcode Name**: Optionally, provide a custom name for the barcode image (the default is `qrcode.png`).

2. **Output**: The QR code image will be saved as a `.png` file inside the `qrcodes` folder.

### Example Run:

```bash
Enter link/text or type 'quit' to exit: https://www.example.com
Enter name of barcode or leave blank: custom_qrcode.png
Barcode custom_qrcode.png has been generated successfully in the 'qrcodes' folder!
```
