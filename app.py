
import streamlit as st

st.set_page_config(
    page_title="COSMO AI LAB",
    page_icon="🧪",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fa;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #153448;
}
.sub-title {
    color: #557080;
    font-size: 16px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown(
    '<div class="main-title">🧪 COSMO AI LAB</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-title">AI Powered Cosmetic Research & Development Platform</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------- SIDEBAR ----------
st.sidebar.title("COSMO AI LAB")
menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Ingredient Database",
        "Batch Calculator",
        "Formula Builder",
        "SOP Generator",
        "COA Generator",
        "Cosmetic AI Assistant"
    ]
)

# ---------- DATABASE ----------
if "ingredients" not in st.session_state:
    st.session_state.ingredients = {
        "Glycerin": {
            "INCI": "Glycerin",
            "Function": "Humectant",
            "Solubility": "Water soluble"
        },
        "Carbopol 940": {
            "INCI": "Carbomer",
            "Function": "Thickener",
            "Solubility": "Dispersible in water"
        },
        "BTMS-50": {
            "INCI": "Behentrimonium Methosulfate, Cetearyl Alcohol",
            "Function": "Conditioning emulsifier",
            "Solubility": "Oil phase"
        },
        "CAPB": {
            "INCI": "Cocamidopropyl Betaine",
            "Function": "Amphoteric surfactant",
            "Solubility": "Water soluble"
        },
        "Panthenol": {
            "INCI": "Panthenol",
            "Function": "Conditioning agent",
            "Solubility": "Water soluble"
        }
    }

# ---------- DASHBOARD ----------
if menu == "Dashboard":

    st.subheader("Welcome to Your Cosmetic R&D Lab")

    c1, c2, c3 = st.columns(3)

    c1.metric("Ingredients", len(st.session_state.ingredients))
    c2.metric("Tools", "6")
    c3.metric("Platform", "Active")

    st.info("Your cosmetic research workspace is ready.")

    st.subheader("Available Modules")

    st.write("🧪 Ingredient Knowledge Database")
    st.write("⚖️ Batch Calculator")
    st.write("📋 Formula Builder")
    st.write("🏭 Manufacturing SOP")
    st.write("📄 COA Generator")
    st.write("🤖 Cosmetic AI Assistant")

# ---------- INGREDIENT DATABASE ----------
elif menu == "Ingredient Database":

    st.header("Ingredient Database")

    name = st.text_input("Search ingredient")

    if name:
        found = False

        for ingredient, details in st.session_state.ingredients.items():
            if name.lower() in ingredient.lower():
                st.subheader(ingredient)
                for key, value in details.items():
                    st.write(key + ":", value)
                found = True

        if not found:
            st.warning("Ingredient not found.")

    st.divider()
    st.subheader("Add New Ingredient")

    new_name = st.text_input("Ingredient name")
    inci = st.text_input("INCI name")
    function = st.text_input("Function")
    solubility = st.text_input("Solubility")

    if st.button("Add Ingredient"):
        if new_name.strip():
            st.session_state.ingredients[new_name] = {
                "INCI": inci,
                "Function": function,
                "Solubility": solubility
            }
            st.success("Ingredient added!")
        else:
            st.error("Enter ingredient name.")

# ---------- BATCH CALCULATOR ----------
elif menu == "Batch Calculator":

    st.header("Batch Calculator")

    batch = st.number_input(
        "Batch size (KG)",
        min_value=0.01,
        value=1.0
    )

    percentage = st.number_input(
        "Ingredient percentage",
        min_value=0.0,
        max_value=100.0,
        value=5.0
    )

    if st.button("Calculate"):
        quantity = batch * 1000 * percentage / 100
        st.success(f"Required quantity: {quantity:.2f} grams")

# ---------- FORMULA BUILDER ----------
elif menu == "Formula Builder":

    st.header("Formula Builder")

    product = st.text_input("Product name")
    batch = st.number_input("Batch size (KG)", min_value=0.01, value=1.0)

    count = st.number_input(
        "Number of ingredients",
        min_value=1,
        max_value=30,
        value=3
    )

    formula = []

    for i in range(int(count)):
        st.write(f"Ingredient {i+1}")
        col1, col2 = st.columns(2)

        with col1:
            ingredient = st.text_input(
                "Ingredient name",
                key=f"ingredient_{i}"
            )

        with col2:
            percent = st.number_input(
                "Percentage",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                key=f"percent_{i}"
            )

        formula.append((ingredient, percent))

    if st.button("Generate Formula"):
        total = sum(p for n, p in formula)

        st.write("Product:", product)
        st.write("Total:", total, "%")

        if abs(total - 100) > 0.01:
            st.error("Formula must total 100%.")
        else:
            st.success("Formula calculation completed!")

            for name, percent in formula:
                quantity = batch * 1000 * percent / 100
                st.write(f"{name}: {percent}% = {quantity:.2f} g")

            st.warning("Draft only. Requires R&D validation.")

# ---------- SOP GENERATOR ----------
elif menu == "SOP Generator":

    st.header("Manufacturing SOP Generator")

    product = st.text_input("Product name")
    batch = st.text_input("Batch size")
    phases = st.text_area("Phase details")
    procedure = st.text_area("Manufacturing procedure")
    qc = st.text_area("Quality control checkpoints")

    if st.button("Generate SOP"):
        st.subheader("SOP Draft")
        st.write("Product:", product)
        st.write("Batch:", batch)
        st.write("Phases:", phases)
        st.write("Procedure:", procedure)
        st.write("QC:", qc)
        st.warning("Requires review and approval before manufacturing.")

# ---------- COA GENERATOR ----------
elif menu == "COA Generator":

    st.header("Certificate of Analysis")

    product = st.text_input("Product name")
    batch = st.text_input("Batch number")
    appearance = st.text_input("Appearance")
    colour = st.text_input("Colour")
    odour = st.text_input("Odour")
    ph = st.text_input("pH")
    viscosity = st.text_input("Viscosity")

    if st.button("Generate COA"):
        coa = f"""
COSMO AI LAB - COA

Product: {product}
Batch Number: {batch}

Appearance: {appearance}
Colour: {colour}
Odour: {odour}
pH: {ph}
Viscosity: {viscosity}

Status: Draft - QC approval required.
"""
        st.text(coa)
        st.download_button(
            "Download COA",
            coa,
            file_name="COSMO_COA.txt"
        )

# ---------- AI ASSISTANT ----------
elif menu == "Cosmetic AI Assistant":

    st.header("Cosmetic AI Assistant")

    st.info("AI model connection will be added in the next development stage.")

    question = st.text_area("Ask your cosmetic R&D question")

    if st.button("Submit Question"):
        if question.strip():
            st.write("Your question:", question)
            st.warning("Live AI connection is not active yet.")

st.divider()
st.caption("COSMO AI LAB | Cosmetic R&D Platform | Version 1.0")
