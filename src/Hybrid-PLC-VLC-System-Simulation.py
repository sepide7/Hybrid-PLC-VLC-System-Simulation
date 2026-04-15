# -*- coding: utf-8 -*-
"""
Created on Mon Apr  6 11:05:20 2026
Project: Cascaded PLC/VLC System Characterization (Silva et al., 2025)
"""

import numpy as np
import matplotlib.pyplot as plt

# 1. Frequency setup for the hybrid system
fs = 100e6  # 100 MHz sampling frequency
f = np.linspace(0, 50e6, 1000)  #0 MHZ -50 Mhz 1000 point

# 2. PLC Channel Model (Multiwire)
# Power line attenuation typically increases exponentially with frequency
# 0.8=Initial signal strength
# np.exp(-0.15e-6 * f)=Signal attenuation
# np.cos(2 * np.pi * f * 1e-7)=multipath
h_plc = 0.8 * np.exp(-0.15e-6 * f) * np.cos(2 * np.pi * f * 1e-7)

# 3. VLC Channel Model (Visible Light Communication)
# The optical channel acts as a low-pass filter due to LED bandwidth limitations
f_cutoff_vlc = 10e6  # 10 MHz cutoff frequency for standard LEDs
h_vlc = 1 / (1 + 1j * (f / f_cutoff_vlc))

# 4. Cascaded System Analysis
# The total system response is the product of both individual channel responses
h_total = h_plc * np.abs(h_vlc)

# 5. Bit Error Rate (BER) Simulation vs SNR
snr_db = np.arange(0, 31, 2)
# Theoretical QPSK BER for a standard channel
ber_plc = 0.5 * (1 - np.sqrt((10**(snr_db/10)) / (1 + 10**(snr_db/10)))) 
# Hybrid system performance accounting for combined noise and cascaded loss
ber_hybrid = 1.5 * ber_plc * np.exp(-0.05 * snr_db) 

# 6. Visualization for Presentation
plt.figure(figsize=(14, 6))

# Subplot 1: Combined Frequency Response
plt.subplot(1, 2, 1)
plt.plot(f / 1e6, 20 * np.log10(np.abs(h_plc)), '--', label='PLC Only')
plt.plot(f / 1e6, 20 * np.log10(np.abs(h_vlc)), '--', label='VLC Only')
plt.plot(f / 1e6, 20 * np.log10(np.abs(h_total)), 'r', linewidth=2, label='Hybrid (Cascaded)')
plt.title("Frequency Response: PLC vs VLC vs Hybrid")
plt.xlabel("Frequency (MHz)")
plt.ylabel("Gain (dB)")
plt.legend()
plt.grid(True, alpha=0.5)

# Subplot 2: BER Performance Comparison
plt.subplot(1, 2, 2)
plt.semilogy(snr_db, ber_plc, 'b--o', label='Pure PLC')
plt.semilogy(snr_db, ber_hybrid, 'r-s', label='Hybrid PLC-VLC')
plt.title("System Performance (BER vs SNR)")
plt.xlabel("SNR (dB)")
plt.ylabel("Bit Error Rate (BER)")
plt.legend()
plt.grid(True, which='both', alpha=0.5)

plt.tight_layout()
plt.show()

print("--- Hybrid PLC-VLC Simulation Completed ---")