import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Page Configuration

st.set_page_config(
    page_title="DriveNet Intelligence",
    page_icon="🚗",
    layout="centered"
)

#  SESSION STATE INIT
if "model_loaded" not in st.session_state:
    st.session_state.model_loaded = False

# LOADER 
if not st.session_state.model_loaded:
    st.markdown("## 🚗 DriveNet Intelligence")
    st.caption("Initializing system, please wait...")

    with st.spinner("Loading AI model and interface..."):
        @st.cache_resource
        def load_model():
            return tf.keras.models.load_model("Intelligence_Model.keras")

        st.session_state.model = load_model()
        st.session_state.model_loaded = True

    st.rerun()  
model = st.session_state.model

# Header
st.title("DriveNet Intelligence")
st.subheader("Vehicle Body Style Classification System")

st.write(
    "DriveNet Intelligence is a cloud-deployed computer vision system designed "
    "to classify vehicle body styles from images."
)
#sidebar
st.sidebar.markdown("### How to Use Vehicle Context")
st.sidebar.info(
    "These inputs describe **physical characteristics visible in the image**, "
    "not brand or market segment.\n\n"
    "Please enter values based on what you SEE in the image:\n\n")

st.sidebar.success("• **Ground Clearance**:\n"
    "  - Low → Car sits close to the road\n"
    "  - Medium → Slightly raised (typical crossover)\n"
    "  - High → Clearly raised, off-road capable\n\n"
    "• **Wheel Arch Design**:\n"
    "  - Smooth → Rounded, body-colored arches\n"
    "  - Pronounced → Squared or cladded arches (SUV-like)\n\n"
    "• **Vehicle Stance**:\n"
    "  - Low Profile → Appears low with a smooth, sloping roof\n"
    "  - Normal → Looks low and flat\n"
    "  - Tall → Looks upright or vertically tall\n\n"
    "• **Wheel Size Relative to Body**:\n"
    "  - Small → Compact wheels\n"
    "  - Medium → Balanced\n"
    "  - Large → Big wheels relative to body height\n\n")
st.sidebar.info(
    "These inputs help the system **resolve ambiguity** when visual cues alone are insufficient."
)

# Tabs
tab1, tab2, tab3 = st.tabs(["Predict", "About", "Model Info"])

# TAB 1: Predict
with tab1:
    st.markdown("### Upload Guidelines")
    st.write(
        "- Use clear images with a single vehicle\n"
        "- Side or angled views work best\n"
        "- Avoid heavily cropped or blurred images\n"
        "- Supported formats: JPG, JPEG, PNG\n"
        "- Refer to the sidebar for guidelines on providing vehicle context inputs."
    )

    
    ground_clearance = st.selectbox(
    "Ground Clearance",
    ["Low", "Medium", "High"],
    help="Estimate how high the vehicle sits off the ground.")

    wheel_arch = st.selectbox(
    "Wheel Arch Design",
    ["Smooth", "Pronounced"],
    help="SUVs usually have pronounced / squared wheel arches.")

    stance = st.selectbox(
    "Vehicle Stance",
    ["Low Profile","Normal", "Tall"],
    help="Sedans typically appear low-slung than hatchback, while SUVs appear tall and upright.")


    wheel_ratio = st.selectbox(
    "Wheel Size Relative to Body",
    ["Small", "Medium", "Large"],
    help="SUVs typically have larger wheels.")



    uploaded_file = st.file_uploader(
        "Upload a vehicle image",
        type=["jpg", "jpeg", "png"]
    )


    def decision_logic(final_label, confidence):

        if final_label == "SUV" and confidence >= 0.60:
            return "AUTO_APPROVE"

        if final_label == "Sedan" and confidence >= 0.55:
            return "AUTO_APPROVE"
        
        if(
        final_label == "Hatchback"
        and confidence >= 0.55):
            return "AUTO_APPROVE"
            
        else:
            return "FLAG_FOR_REVIEW"
                   
    def preprocess_image(image):
      image = image.resize((224, 224))
      image = np.array(image) / 255.0
      image = np.expand_dims(image, axis=0)
      return image


    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        input_tensor = preprocess_image(image)
        st.image(image, caption="Uploaded Image", use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Predict Body Style"):
                with st.spinner("Processing image..."):
                    preds = model.predict(input_tensor)
                    predicted_index = np.argmax(preds)
                    confidence = np.max(preds)
                    class_names = ['Hatchback', 'SUV', 'Sedan']

                    predicted_class = class_names[predicted_index]


                final_label = predicted_class
                reason = "Model prediction accepted."

                hatch_prob = preds[0][0]
                sedan_prob = preds[0][2]
                suv_prob = preds[0][1]

                #MISTAKING SUV AS HATCHBACK
                if (final_label == "Hatchback" and (ground_clearance == "High" or (wheel_arch == "Pronounced" and stance == "Tall") )):
                     final_label = "SUV"
                     reason += "Physical constraints make hatchback impossible."

                #SECURING SEDAN BY AVOIDING CONFUSION
                elif (final_label == "Sedan" and ground_clearance == "Low" and stance == "Low Profile" and sedan_prob >= 0.65 ):
                    final_label = "Sedan"
                    reason += "it is an sedan by Geometry"
                    
                #MISTAKING HATCHBACK AS SEDAN
                elif ( final_label == "Sedan"
                   and hatch_prob >= 0.10
                   and (ground_clearance == "Low" or ground_clearance == "Medium")
                   and (stance == "Normal" or stance == "Low Profile") and wheel_arch == "Smooth"):
                     
                     final_label = "Hatchback"
                     reason += "Compact vehicle cues with close hatchback probability."

                #MISTAKING SUV AS SEDAN
                elif (final_label == "Sedan" and (ground_clearance == "High" or (wheel_arch == "Pronounced" or stance == "Tall") )):
                
                
                    final_label = "SUV"
                    reason += " SUV enforced by physical constraints."
                
                st.subheader("Predicted Class:")
                st.success(final_label)
                st.write("Confidence:",confidence)
                


                decision = decision_logic(final_label, confidence)

                st.subheader("Status:")
                if decision == "AUTO_APPROVE":
                     st.success("Auto-approved")
                else:
                    st.warning("Flagged for manual review")

                st.subheader("Decision Reasoning:")
                st.info(reason)

        
        with col2:
            if st.button("Reset"):
               st.rerun()

# TAB 2: About
with tab2:
    st.markdown("### About DriveNet Intelligence")

    st.write(
        "DriveNet Intelligence is a **student-built portfolio project** created to "
        "demonstrate how deep learning–based computer vision systems can be integrated "
        "into a real-world web application."
    )

    st.write(
        "The system focuses on learning **visual shape and structure** of vehicles "
        "instead of brand-specific features."
    )


    st.write(
    "DriveNet Intelligence is **not a simple image classifier** that blindly assigns labels "
    "based on a neural network output.\n\n"

    "Modern vehicles—especially SUVs, crossovers, and hatchbacks—share significant visual overlap. "
    "A pure CNN trained only on images can produce confident but **physically incorrect predictions**, "
    "such as classifying a high-clearance SUV as a hatchback.\n\n"

    "To address this, DriveNet Intelligence is designed as a **decision-support system**, not just "
    "a deep learning model."
)


    st.markdown("#### Supported Vehicle Body Styles")
    st.markdown(
        "- Sedan\n"
        "- SUV\n"
        "- Hatchback"
    )

# TAB 3: Model Info
with tab3:
    st.markdown("### Model Information")

    st.write("**Model Type:** Convolutional Neural Network (CNN)")
    st.write("**Input Image Size:** 224 × 224")
    st.write("**Number of Classes:** 3")
    st.write("**Classes:** Sedan, SUV, Hatchback")
    st.write("**Deployment:** Streamlit Cloud")
    

# Footer
st.markdown("---")
st.caption(
    "DriveNet Intelligence • Student Project • Educational & Non-commercial • 2026"
)
#END OF PROGRAM
