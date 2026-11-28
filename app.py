
import streamlit as st
import pandas as pd
import plotly.express as px

from dictionary_generator import (
    generate_dictionary,
    save_dictionary
)

from hash_analyzer import (
    generate_hash,
    identify_hash,
    verify_hash,
    demo_credentials
)

from brute_force_simulator import (
    simulate_brute_force
)

from password_analyzer import (
    analyze_password
)

from report_generator import (
    generate_report
)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Credential Security Suite",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# CUSTOM STYLING

st.markdown("""
<style>

.stApp {
    background-color: #0e1117;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: #38bdf8;
}

[data-testid="stMetric"] {
    background-color: #172033;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #334155;
}

.stButton > button {
    background-color: #0284c7;
    color: white;
    border-radius: 8px;
    border: none;
}

.stDownloadButton > button {
    background-color: #15803d;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "audit_records" not in st.session_state:
    st.session_state.audit_records = []

if "wordlist" not in st.session_state:
    st.session_state.wordlist = []

if "generated_hash" not in st.session_state:
    st.session_state.generated_hash = ""

if "simulation" not in st.session_state:
    st.session_state.simulation = None

if "strength_result" not in st.session_state:
    st.session_state.strength_result = None


def add_record(module, result, risk="Informational"):

    st.session_state.audit_records.append({
        "Module": module,
        "Result": result,
        "Risk": risk
    })


# SIDEBAR

st.sidebar.title("🛡️ Security Suite")

st.sidebar.caption(
    "Credential Security Assessment"
)

module = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Dictionary Generator",
        "Hash Analysis",
        "Brute-Force Simulator",
        "Password Strength Analyzer",
        "Audit Report",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.success("Lab Environment Active")

st.sidebar.caption(
    "Educational Cybersecurity Project"
)


# MAIN HEADER

st.title(
    "🔐 Password Cracking & Credential Attack Suite"
)

st.caption(
    "Password Security | Hash Analysis | "
    "Risk Assessment | Security Auditing"
)

st.warning(
    "Use synthetic test data only. "
    "Do not enter actual account passwords."
)


# MODULE 1: DASHBOARD

if module == "Dashboard":

    st.header("📊 Security Assessment Dashboard")

    records = st.session_state.audit_records

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Core Modules", 5)

    col2.metric("Active Modules", 5)

    col3.metric("Total Assessments", len(records))

    high_risk = sum(
        record["Risk"] in ["High", "Critical"]
        for record in records
    )

    col4.metric("High Risk Findings", high_risk)

    st.divider()

    st.subheader("Available Security Modules")

    left, right = st.columns(2)

    with left:

        st.info(
            "📚 Dictionary Generator\n\n"
            "Generate and export synthetic wordlists."
        )

        st.info(
            "🔑 Hash Analysis\n\n"
            "Generate, identify and verify hashes."
        )

        st.info(
            "⚡ Brute-Force Simulator\n\n"
            "Calculate theoretical password resistance."
        )

    with right:

        st.info(
            "🛡️ Password Strength Analyzer\n\n"
            "Evaluate password complexity and risk."
        )

        st.info(
            "📄 Audit Report\n\n"
            "Export PDF and CSV assessment reports."
        )

    if records:

        df = pd.DataFrame(records)

        counts = (
            df["Risk"]
            .value_counts()
            .rename_axis("Risk")
            .reset_index(name="Count")
        )

        fig = px.pie(
            counts,
            names="Risk",
            values="Count",
            hole=0.5,
            title="Assessment Risk Distribution",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Recent Assessments")

        st.dataframe(
            df.tail(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Run the security modules to populate "
            "the dashboard with assessment results."
        )


# MODULE 2: DICTIONARY GENERATOR

elif module == "Dictionary Generator":

    st.header("📚 Dictionary Generator")

    st.write(
        "Generate synthetic password samples "
        "for controlled security demonstrations."
    )

    if st.button("Generate Wordlist"):

        words = generate_dictionary()

        st.session_state.wordlist = words

        save_dictionary(words)

        add_record(
            "Dictionary Generator",
            f"{len(words)} synthetic samples generated"
        )

        st.success(
            "Wordlist generated successfully!"
        )

    if st.session_state.wordlist:

        words = st.session_state.wordlist

        st.metric(
            "Total Password Samples",
            len(words)
        )

        st.code("\n".join(words))

        st.download_button(
            "Download Wordlist",
            data="\n".join(words),
            file_name="wordlist.txt",
            mime="text/plain"
        )


# MODULE 3: HASH ANALYSIS

elif module == "Hash Analysis":

    st.header("🔑 Hash Analysis Module")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Hash Generator",
        "Hash Identifier",
        "Hash Verification",
        "Credential Storage Demo"
    ])

    with tab1:

        password = st.text_input(
            "Enter synthetic password",
            type="password",
            key="hash_password"
        )

        algorithm = st.selectbox(
            "Hash Algorithm",
            ["md5", "sha1", "sha256", "sha512"]
        )

        if st.button("Generate Hash"):

            if password:

                result = generate_hash(
                    password, algorithm
                )

                st.session_state.generated_hash = result

                add_record(
                    "Hash Generator",
                    f"{algorithm.upper()} hash generated"
                )

                st.success(
                    "Hash generated successfully!"
                )

            else:

                st.warning(
                    "Enter a synthetic password."
                )

        if st.session_state.generated_hash:

            result = st.session_state.generated_hash

            st.code(result)

            st.metric(
                "Hash Length",
                len(result)
            )

            st.download_button(
                "Download Hash",
                result,
                file_name="generated_hash.txt"
            )

        st.caption(
            "These raw hash algorithms are demonstrated "
            "for learning, not recommended for password storage."
        )

    with tab2:

        hash_input = st.text_area(
            "Enter demonstration hash"
        )

        if st.button("Identify Hash"):

            if hash_input.strip():

                result = identify_hash(hash_input)

                st.success(result)

                add_record(
                    "Hash Identifier",
                    result
                )

            else:

                st.warning("Enter a hash.")

    with tab3:

        test_password = st.text_input(
            "Enter sample password",
            type="password",
            key="verify_password"
        )

        target_hash = st.text_input(
            "Enter expected hash"
        )

        verify_algorithm = st.selectbox(
            "Verification Algorithm",
            ["md5", "sha1", "sha256", "sha512"]
        )

        if st.button("Verify Hash"):

            if test_password and target_hash:

                matched = verify_hash(
                    test_password,
                    target_hash,
                    verify_algorithm
                )

                if matched:

                    st.success(
                        "Password hash matches!"
                    )

                    add_record(
                        "Hash Verification",
                        "Hash matched"
                    )

                else:

                    st.error(
                        "Password hash does not match."
                    )

                    add_record(
                        "Hash Verification",
                        "Hash did not match"
                    )

            else:

                st.warning(
                    "Complete both input fields."
                )

    with tab4:

        st.subheader(
            "Credential Storage Demonstration"
        )

        st.dataframe(
            pd.DataFrame(demo_credentials()),
            use_container_width=True,
            hide_index=True
        )

        st.info(
            "Linux uses protected shadow records. "
            "Windows uses SAM for local account "
            "credential information."
        )

        st.warning(
            "All displayed records are synthetic. "
            "No real credentials are extracted."
        )

        st.download_button(
            "Download Mock Records",
            pd.DataFrame(
                demo_credentials()
            ).to_csv(index=False),
            file_name="mock_credentials.csv",
            mime="text/csv"
        )


# MODULE 4: BRUTE-FORCE SIMULATOR

elif module == "Brute-Force Simulator":

    st.header("⚡ Brute-Force Simulator")

    st.info(
        "Mathematical simulation only. "
        "No real password cracking is performed."
    )

    length = st.slider(
        "Password Length",
        1, 24, 8
    )

    col1, col2 = st.columns(2)

    with col1:

        lowercase = st.checkbox(
            "Lowercase (a-z)",
            value=True
        )

        uppercase = st.checkbox(
            "Uppercase (A-Z)",
            value=True
        )

    with col2:

        digits = st.checkbox(
            "Numbers (0-9)",
            value=True
        )

        symbols = st.checkbox(
            "Special Characters",
            value=False
        )

    speed = st.number_input(
        "Hypothetical Attempts Per Second",
        min_value=1,
        max_value=1000000000,
        value=1000,
        step=1000
    )

    incremental = st.checkbox(
        "Include shorter password lengths"
    )

    if st.button("Run Simulation"):

        try:

            result = simulate_brute_force(
                length,
                lowercase,
                uppercase,
                digits,
                symbols,
                speed,
                incremental
            )

            st.session_state.simulation = result

            add_record(
                "Brute-Force Simulator",
                "Average theoretical time: "
                + result["Average Time"]
            )

            st.success(
                "Simulation completed successfully!"
            )

        except ValueError as error:

            st.session_state.simulation = None

            st.error(str(error))

    if st.session_state.simulation:

        result = st.session_state.simulation

        a, b, c = st.columns(3)

        a.metric(
            "Character Set Size",
            result["Character Set Size"]
        )

        b.metric(
            "Total Combinations",
            f'{result["Total Combinations"]:.3e}'
        )

        c.metric(
            "Average Estimated Time",
            result["Average Time"]
        )

        st.write(
            "**Worst Case Time:**",
            result["Worst Case Time"]
        )

        chart_data = pd.DataFrame({
            "Scenario": [
                "Average Case",
                "Worst Case"
            ],
            "Seconds": [
                result["Average Seconds"],
                result["Worst Case Seconds"]
            ]
        })

        fig = px.bar(
            chart_data,
            x="Scenario",
            y="Seconds",
            color="Scenario",
            title="Estimated Time Comparison",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            "Actual cracking resistance depends on "
            "password predictability, hashing algorithm, "
            "hardware and authentication rate limits."
        )


# MODULE 5: PASSWORD STRENGTH ANALYZER

elif module == "Password Strength Analyzer":

    st.header("🛡️ Password Strength Analyzer")

    password = st.text_input(
        "Enter a synthetic password",
        type="password",
        key="strength_password"
    )

    if st.button("Analyze Password"):

        if password:

            result = analyze_password(password)

            st.session_state.strength_result = result

            add_record(
                "Password Strength Analyzer",
                result["Strength"] +
                f' - Score {result["Score"]}/100',
                result["Risk"]
            )

        else:

            st.warning(
                "Enter a synthetic password."
            )

    if st.session_state.strength_result:

        result = st.session_state.strength_result

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Strength Score",
            f'{result["Score"]}/100'
        )

        col2.metric(
            "Estimated Entropy",
            f'{result["Estimated Entropy"]} bits'
        )

        col3.metric(
            "Risk Level",
            result["Risk"]
        )

        st.progress(result["Score"] / 100)

        if result["Risk"] in ["High", "Critical"]:

            st.error(result["Strength"])

        elif result["Risk"] == "Medium":

            st.warning(result["Strength"])

        else:

            st.success(result["Strength"])

        st.subheader("Complexity Analysis")

        checks = {
            "Password Length": result["Length"],
            "Lowercase": result["Lowercase"],
            "Uppercase": result["Uppercase"],
            "Numbers": result["Digits"],
            "Symbols": result["Symbols"],
            "Common Password": result["Common Password"],
            "Predictable Pattern":
                result["Predictable Pattern"]
        }

        for name, value in checks.items():

            st.write(f"**{name}:** {value}")

        st.subheader("Security Recommendations")

        for recommendation in result[
            "Recommendations"
        ]:

            st.info(recommendation)

        st.caption(
            "Strength scores and entropy values "
            "are educational estimates."
        )


# MODULE 6: AUDIT REPORT

elif module == "Audit Report":

    st.header("📄 Security Audit Report")

    records = st.session_state.audit_records

    if records:

        df = pd.DataFrame(records)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Assessments",
            len(records)
        )

        col2.metric(
            "Critical Findings",
            sum(
                r["Risk"] == "Critical"
                for r in records
            )
        )

        col3.metric(
            "High Risk Findings",
            sum(
                r["Risk"] == "High"
                for r in records
            )
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        pdf_data = generate_report(records)

        st.download_button(
            "Download PDF Audit Report",
            data=pdf_data,
            file_name="security_audit_report.pdf",
            mime="application/pdf"
        )

        st.download_button(
            "Download CSV Audit Report",
            data=df.to_csv(index=False),
            file_name="security_audit_report.csv",
            mime="text/csv"
        )

        if st.button("Clear Audit Records"):

            st.session_state.audit_records = []

            st.rerun()

    else:

        st.info(
            "No assessment records available. "
            "Run the security modules first."
        )


# ABOUT PROJECT

elif module == "About Project":

    st.header("About the Project")

    st.markdown("""
    ### Password Cracking & Credential Attack Suite

    This project is an educational cybersecurity
    toolkit developed using Python and Streamlit.

    ### Objectives

    - Understand password security.
    - Demonstrate cryptographic hash formats.
    - Evaluate password robustness.
    - Simulate theoretical brute-force resistance.
    - Generate security assessment reports.

    ### Technologies

    Python, Streamlit, Pandas, Plotly,
    Hashlib and ReportLab.

    ### Ethical Scope

    The application uses synthetic data and
    mathematical simulations. It does not perform
    attacks against real accounts or extract
    protected operating system credentials.
    """)


# FOOTER

st.divider()

st.caption(
    "Password Cracking & Credential Attack Suite | "
    "Cybersecurity Internship Project"
)
