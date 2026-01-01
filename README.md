# 🚗 DriveNet Intelligence  
### Constraint-Aware Vehicle Body Style Decision System

DriveNet Intelligence is a **cloud-deployed computer vision system** that identifies vehicle body styles from images while explicitly accounting for real-world ambiguity.  
Unlike traditional CNN-only classifiers, this project combines **deep learning predictions with structural reasoning** to prevent physically implausible results.

---

## 📌 Project Motivation

Modern vehicles—especially **sedans, hatchbacks, SUVs, and crossovers**—exhibit significant visual overlap.  
A standalone CNN, even with good accuracy, can produce **confident but incorrect predictions**, such as:

- Classifying a high-ground-clearance SUV as a hatchback  
- Mislabeling a low-profile sedan as a hatchback due to rear design similarities  

This project was built to address **that exact problem**.

---

## 🎯 Business Problem

Many real-world systems rely on vehicle body type identification from images, including
automotive marketplaces, insurance platforms, fleet analytics, and compliance workflows.

In practice, modern vehicle designs—especially sedans, hatchbacks, SUVs, and crossovers—
exhibit strong visual overlap. As a result, systems that rely solely on image-based
classification often produce **confident but incorrect labels**, such as identifying a
high-clearance SUV as a hatchback or misclassifying a low-profile sedan.

These errors are not just technical inaccuracies—they can lead to:
- incorrect pricing or categorization
- faulty automation decisions
- loss of trust in AI-assisted systems

The core business challenge is **not achieving high model accuracy**, but ensuring that
automated decisions are **physically plausible, explainable, and safe to deploy**.

---

## ❓ Why This Problem Is Hard

A single image rarely contains enough information to reliably distinguish between
modern vehicle body styles. Factors such as camera angle, cropping, design convergence,
and crossover styling make purely visual classification unreliable.

A traditional CNN, even when well-trained, lacks awareness of physical constraints
such as ground clearance, stance, and vehicle geometry—features that humans naturally
use when identifying vehicles.

---

## 🧠 Core Idea

> **The model proposes. The system disposes.**

DriveNet Intelligence is **not just a CNN classifier**.  
It is a **decision-support system** that enforces physical plausibility before approving predictions.

---

## 🏗️ System Architecture

| Layer | Description |
|------|------------|
| **Vision Layer** | CNN (MobileNetV2-based) extracts visual patterns and outputs class probabilities |
| **Context Layer** | User-provided structural cues (ground clearance, stance, wheel design, etc.) |
| **Decision Layer** | Constraint-based logic prevents impossible or unsafe classifications |
| **Approval Layer** | Determines whether a prediction can be auto-approved or flagged |

---

## 🎯 Supported Classes

- **Sedan**
- **SUV**
- **Hatchback**

> Note: Crossovers are handled through **constraint logic**, not as a separate class.

---

## 🧩 Vehicle Context Inputs (Sidebar)

Users provide **observable physical cues** based on the uploaded image:

| Input | Description |
|-----|------------|
| **Ground Clearance** | Low / Medium / High |
| **Wheel Arch Design** | Smooth / Pronounced |
| **Vehicle Stance** | Low Profile / Normal / Tall |
| **Wheel Size (Relative)** | Small / Medium / Large |

These inputs represent **what a human naturally considers**, but a CNN cannot reliably infer from a single image.

---

## 🧠 Key Design Decisions

### ✅ Why Sedans Are Treated as Low Profile
Through extensive testing, it was observed that:
- True sedans almost always exhibit a **low profile with a sloping roofline**
- Hatchbacks tend to have a **more upright rear profile**
- Crossovers blur visual boundaries and require constraint handling

As a result, **low Profile stance became a factor for decisive cue** to prevent:
- Sedans being misclassified as hatchbacks
- Incorrect auto-approvals

This decision significantly improved real-world reliability.

---

## 🚦 Decision Logic Philosophy

- **Hard constraints** prevent physically impossible outcomes  
  - e.g., High ground clearance ≠ Hatchback
- **Soft constraints** resolve ambiguity  
  - e.g., Close probabilities → “possible” labels
- **Auto-approval is conservative**  
  - High confidence + physical plausibility required
- **Uncertain cases are flagged**, not forced

---

## 📊 Model Performance (Reality-Aware)

This project **does not chase inflated accuracy numbers**.

- Dataset intentionally includes **noisy, real-world images**
- Performance trade-offs were accepted to improve **safety and correctness**
- The system prioritizes:
  - Plausibility
  - Explainability
  - Robust behavior

---

## ☁️ Deployment

- **Framework:** Streamlit
- **Deployment:** Streamlit Cloud
- **Model Format:** TensorFlow / Keras (`.keras`)

---

## ⚠️ Disclaimer

> This project is an **educational portfolio project**.  
> It is **not intended for production, commercial, or safety-critical use**.

Predictions depend on:
- Image quality
- Correct user-provided context
- Visual ambiguity inherent in modern vehicle design

---

## 🔍 What This Project Demonstrates

- Deep Learning integration in real systems
- Handling ambiguity instead of hiding it
- Constraint-based AI design
- Responsible automation decisions
- System-level thinking beyond model accuracy

---

## 🚀 Future Improvements

- Automatic extraction of structural cues from images
- Multi-view image support
- Brand-aware contextual reasoning
- Expanded dataset with controlled labeling

---

## 🧾 Summary

DriveNet Intelligence demonstrates that **reliable AI systems are built by combining models with reasoning**, not by relying on models alone.

> **Accuracy impresses demos.  
Correctness earns trust.**

---

**Author:** Asrin Ryan C
**Year:** 2026
**Project Type:** Educational / Portfolio  
