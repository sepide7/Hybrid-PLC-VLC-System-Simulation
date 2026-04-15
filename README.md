# 📡 Hybrid PLC-VLC System Simulation

## 📖 Overview
This project presents a simulation of a **hybrid communication system** that combines:

- Power Line Communication (PLC)
- Visible Light Communication (VLC)

The system is modeled as a **cascaded channel**, inspired by recent research (Silva et al., 2025), to evaluate:

- Frequency response
- Signal attenuation
- Bit Error Rate (BER) performance

---

## 🎯 Objectives

- Model PLC channel with multipath and attenuation
- Model VLC channel as a low-pass optical system
- Analyze the cascaded hybrid system
- Compare BER performance between:
  - Pure PLC
  - Hybrid PLC-VLC

---

## ⚙️ System Model

### 🔌 PLC Channel
- Exponential attenuation with frequency
- Multipath effect modeled using cosine function

### 💡 VLC Channel
- Modeled as a low-pass filter
- Limited by LED bandwidth (~10 MHz)

### 🔗 Hybrid System
The overall system response is:


H_total = H_PLC × |H_VLC|


---

## 📊 Simulation Results

### 1. Frequency Response
- Comparison between PLC, VLC, and Hybrid system
- Hybrid system shows combined attenuation effects

### 2. BER vs SNR
- QPSK-based theoretical BER
- Hybrid system shows improved performance under certain SNR conditions

---

## 🖥️ How to Run

### 1. Clone the repository:
```bash
git clone https://github.com/yourusername/Hybrid-PLC-VLC-System-Simulation.git
cd Hybrid-PLC-VLC-System-Simulation
2. Install dependencies:
pip install -r requirements.txt
3. Run the simulation:
python main.py
📈 Output

The script generates:

Frequency response plot (dB vs MHz)
BER vs SNR comparison (log scale)
🧪 Technologies Used
Python
NumPy
Matplotlib
📚 Reference

Silva, et al. (2025)
Hybrid PLC-VLC Communication Systems

👩‍💻 Author

Sepide Khoshnood
MSc Student – Electrical & Electronics Engineering
Focus: Machine Learning, Communication Systems, Signal Processing

⭐ Future Work
Add OFDM modulation
Introduce impulsive noise (Bernoulli-Gaussian)
Real channel measurements
Deep learning-based channel estimation
📬 Contributions

Feel free to fork, improve, and submit pull requests 🚀

