
# SAP Procure-to-Pay (P2P) Process – Simulation Project

This project presents a structured simulation of the **Procure-to-Pay (P2P) cycle in SAP Material Management (MM)**. It includes a Python-based tool that generates SAP-like interface screenshots to visually represent key procurement steps for academic documentation and learning purposes.


## 📌 Overview
The Procure-to-Pay (P2P) process is a core business workflow that manages procurement activities from identifying material requirements to completing vendor payments. This project demonstrates the end-to-end flow in a simplified and visual manner.

The following stages are covered:
- Purchase Requisition (PR)
- Request for Quotation (RFQ)
- Vendor Selection
- Purchase Order (PO)
- Goods Receipt (GR)
- Invoice Verification
- Payment Processing


## 🚀 Features
- Simulation of SAP MM transaction screens using Python
- Clean and structured UI resembling SAP interface
- Covers key procurement steps:
  - **ME51N** – Purchase Requisition  
  - **ME21N** – Purchase Order  
  - **MIGO** – Goods Receipt  
  - **MIRO** – Invoice Verification  
- Custom company header included in screenshots
- Suitable for reports, presentations, and viva demonstrations

---

## 🛠️ Tech Stack
- **Python**
- **Pillow (PIL)** – for image generation

---

## ▶️ How to Run

1. Install the required library:
   ```bash
   pip install pillow

2. Execute the script <br>
    python p2p.py

## Output

The script generates SAP-style screenshots for:

Purchase Requisition 
      <img width="548" height="314" alt="image" src="https://github.com/user-attachments/assets/1ae21060-eaa6-4898-a1a0-0abea94055a4" />
      Fig 1: PR Creation (ME51N)<br><br>
Purchase Order 
      <img width="516" height="322" alt="image" src="https://github.com/user-attachments/assets/7570a7d4-17d2-4b56-b720-8d52ca4831dd" />
      Fig 2: PO Creation (ME21N)<br><br> 
Goods Receipt 
      <img width="488" height="279" alt="image" src="https://github.com/user-attachments/assets/d39034cf-9617-48f7-8b69-2d23744ab5a4" />
      Fig 3: Goods Receipt<br><br>
Invoice Verification 
      <img width="527" height="294" alt="image" src="https://github.com/user-attachments/assets/a471f69e-eedf-4053-9b3b-53e4913884eb" />
      Fig 4:Invoice Verification<br>

These outputs can be directly used in project reports and documentation.

## 🎯 Use Cases
Academic ERP/SAP project submissions<br>
Understanding procurement workflows<br>
Visual documentation for reports<br>
Viva and presentation support<br>

## 🔮 Future Improvements
Add RFQ and vendor comparison screens<br>
Enhance UI to resemble SAP Fiori design<br>
Introduce workflow automation simulation<br>
Develop a web-based interface for dynamic generation<br>

## 👩‍💻 Author
Rishika Mal<br>
23051527, B.Tech CSE, KIIT University
