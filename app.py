import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(
    page_title="Mapped Out Solutions - Project Management Web App Demo",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Mapped Out Solutions Project Management Model")
st.subheader("Scalable web application demonstration")

# Sidebar navigation
st.sidebar.header("Navigation")
demo_page = st.sidebar.radio(
    "Select section",
    options=[
        "🏠 Home",
        "🔍 Project Classification Wizard",
        "📋 Initiation",
        "📋 Planning",
        "📋 Execution",
        "📋 Monitoring & Controlling",
        "📋 Closure",
        "📚 Document Library & Templates",
        "📊 Dashboards & Insights",
        "📖 Knowledge Base"
    ]
)

# Session state initialisation
if "project_data" not in st.session_state:
    st.session_state.project_data = {
        "classification": None,
        "project_name": "",
        "size": None,
        "checklists": {
            "initiation": [False] * 10,
            "planning": [False] * 10,
            "execution": [False] * 10,
            "monitoring": [False] * 10,
            "closure": [False] * 10
        },
        "templates": {},
        "lessons_learned": []
    }

# HOME PAGE
if demo_page == "🏠 Home":
    st.success("Prototype ready for demonstration")
    if st.session_state.project_data.get("size"):
        size = st.session_state.project_data["size"]
        name = st.session_state.project_data.get("project_name", "Untitled Project")
        st.metric("Current Project", name, f"{size} – All phases complete")
        col1, col2, col3, col4 = st.columns(4)
        with col1: st.metric("Initiation", "100%", "Complete")
        with col2: st.metric("Planning", "100%", "Complete")
        with col3: st.metric("Execution", "100%", "Complete")
        with col4: st.metric("Monitoring", "100%", "Complete")
    else:
        st.info("Complete the Project Classification Wizard to begin a live project.")
    st.info("This Streamlit demonstration proves the entire Opportunity Canvas value proposition: scalability, automation, cloud accessibility, and built-in knowledge sharing.")

# PROJECT CLASSIFICATION WIZARD
elif demo_page == "🔍 Project Classification Wizard":
    st.header("Project Classification Wizard")
    st.markdown("**Follow the exact process in Mapped Out Solutions Model section 2.3**")
    project_name = st.text_input("Project Title", value=st.session_state.project_data.get("project_name", ""), placeholder="e.g. Website redesign for local bakery")
    if project_name:
        st.session_state.project_data["project_name"] = project_name
    st.divider()
    st.subheader("Step 1: Budget")
    budget = st.number_input("Estimated total budget (AUD)", min_value=0, value=20000, step=1000)
    st.subheader("Step 2: Duration")
    duration_months = st.number_input("Estimated duration (months)", min_value=1, value=2, step=1)
    st.subheader("Step 3: Complexity")
    stakeholders = st.number_input("Number of stakeholders", min_value=1, value=3, step=1)
    tech_complexity = st.selectbox("Technical complexity level", options=["Low (basic tools)", "Medium (moderate integration)", "High (advanced systems, regulatory)"])
    risk_level = st.selectbox("Overall risk level", options=["Low", "Medium", "High"])
    st.subheader("Step 4: Team Size")
    team_size = st.number_input("Number of team members", min_value=1, value=3, step=1)
    if st.button("Classify Project", type="primary", use_container_width=True):
        budget_score = 1 if budget < 50000 else 2 if budget <= 500000 else 3
        duration_score = 1 if duration_months < 3 else 2 if duration_months <= 12 else 3
        complexity_score = 1 if (stakeholders <= 3 and tech_complexity == "Low" and risk_level == "Low") else 2 if (stakeholders <= 10 and tech_complexity != "High" and risk_level != "High") else 3
        team_score = 1 if team_size < 5 else 2 if team_size <= 20 else 3
        weighted_score = (budget_score * 0.30) + (duration_score * 0.25) + (complexity_score * 0.25) + (team_score * 0.20)
        if weighted_score < 1.6:
            project_size = "Small"
        elif weighted_score < 2.4:
            project_size = "Medium"
        else:
            project_size = "Large"
        st.session_state.project_data["classification"] = {
            "project_name": project_name,
            "budget": budget,
            "duration_months": duration_months,
            "stakeholders": stakeholders,
            "tech_complexity": tech_complexity,
            "risk_level": risk_level,
            "team_size": team_size,
            "weighted_score": round(weighted_score, 2),
            "size": project_size
        }
        st.session_state.project_data["size"] = project_size
        st.success(f"✅ Project classified as **{project_size}** (weighted score: {weighted_score:.2f})")
        st.subheader("Classification Results")
        col1, col2 = st.columns([2, 1])
        with col1:
            labels = ["Budget (30%)", "Duration (25%)", "Complexity (25%)", "Team Size (20%)"]
            values = [budget_score/3*30, duration_score/3*25, complexity_score/3*25, team_score/3*20]
            fig = px.pie(names=labels, values=values, title="Weighted Scoring Breakdown")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            st.metric("Recommended Project Size", project_size, f"Score {weighted_score:.2f}/3.0")

# INITIATION PHASE
elif demo_page == "📋 Initiation":
    if not st.session_state.project_data.get("size"):
        st.warning("Please complete the Project Classification Wizard first.")
    else:
        size = st.session_state.project_data["size"]
        st.header(f"Initiation Phase – {size} Project")
        tab1, tab2, tab3 = st.tabs(["Project Charter", "Stakeholder Register", "Feasibility Report (Medium/Large only)"])
        with tab1:
            st.subheader("Project Charter")
            charter = st.session_state.project_data.setdefault("templates", {}).setdefault("charter", {
                "title": st.session_state.project_data.get("project_name", ""),
                "manager": "Lauris (Demo PM)",
                "date": datetime.today().strftime("%d/%m/%Y"),
                "objectives": "Deliver project on time and within budget with 95 percent stakeholder satisfaction.",
                "scope_in": "All deliverables listed in WBS.",
                "scope_out": "Ongoing maintenance.",
                "risks": "See Risk Register."
            })
            charter["title"] = st.text_input("Project Title", value=charter["title"])
            charter["manager"] = st.text_input("Project Manager", value=charter["manager"])
            charter["date"] = st.date_input("Date", value=datetime.today())
            charter["objectives"] = st.text_area("Objectives (SMART goals)", value=charter["objectives"], height=120)
            col_a, col_b = st.columns(2)
            with col_a:
                charter["scope_in"] = st.text_area("Scope Inclusions", value=charter["scope_in"], height=100)
            with col_b:
                charter["scope_out"] = st.text_area("Scope Exclusions", value=charter["scope_out"], height=100)
            if size in ["Medium", "Large"]:
                charter["risks"] = st.text_area("Key Risks & Mitigations", value=charter["risks"], height=80)
            if st.button("Save Charter & Generate PDF (demo export)"):
                st.success("Charter saved.")
                st.download_button("Download Charter as Markdown", data=str(charter), file_name="Project_Charter.md")
        with tab2:
            st.subheader("Stakeholder Register")
            if "stakeholder_df" not in st.session_state.project_data["templates"]:
                st.session_state.project_data["templates"]["stakeholder_df"] = pd.DataFrame({
                    "Name": ["John Doe"] if size == "Small" else ["John Doe", "Jane Smith"],
                    "Role": ["Client"] if size == "Small" else ["Client", "Team Lead"],
                    "Contact Info": ["john@example.com"] if size == "Small" else ["john@example.com", "jane@example.com"],
                    "Influence": ["High"] if size == "Small" else ["High", "Medium"],
                    "Interest": ["High"] if size == "Small" else ["High", "High"],
                    "Engagement Strategy": ["Weekly updates"] if size == "Small" else ["Weekly updates", "Daily stand-ups"]
                })
            df = st.data_editor(st.session_state.project_data["templates"]["stakeholder_df"], num_rows="dynamic", use_container_width=True)
            st.session_state.project_data["templates"]["stakeholder_df"] = df
        with tab3:
            if size == "Small":
                st.info("Feasibility Report not required for Small projects.")
            else:
                st.subheader("Feasibility Report")
                st.text_area("Executive Summary", "Proposed project is viable with strong ROI.")
                if size == "Large":
                    st.text_area("Technical Feasibility", "Requirements and constraints listed.")
                    st.text_area("Financial Feasibility", "Cost estimate and ROI/NPV calculations.")
        st.subheader("Initiation Checklist")
        checklist_items = [item for item in [
            "Project charter drafted and approved",
            "Key stakeholders identified and registered",
            "Objectives defined (SMART criteria)",
            "Scope boundaries established",
            "Initial risks identified",
            "Governance structure defined" if size in ["Medium", "Large"] else None,
            "Kickoff meeting held" if size in ["Medium", "Large"] else None,
            "Feasibility study completed" if size == "Large" else None,
            "Budget approved",
            "Project profile created in web app"
        ] if item]
        for i, item in enumerate(checklist_items):
            st.session_state.project_data["checklists"]["initiation"][i] = st.checkbox(item, value=st.session_state.project_data["checklists"]["initiation"][i])
        progress = sum(st.session_state.project_data["checklists"]["initiation"]) / len(checklist_items) if checklist_items else 0
        st.progress(progress)
        st.metric("Checklist Completion", f"{int(progress*100)}%")

# PLANNING PHASE
elif demo_page == "📋 Planning":
    if not st.session_state.project_data.get("size"):
        st.warning("Please complete the Project Classification Wizard first.")
    else:
        size = st.session_state.project_data["size"]
        st.header(f"Planning Phase – {size} Project")
        tab1, tab2, tab3 = st.tabs(["Work Breakdown Structure (WBS)", "Gantt Chart", "Risk Management Plan"])
        with tab1:
            st.subheader("Work Breakdown Structure (WBS)")
            if "wbs_df" not in st.session_state.project_data["templates"]:
                initial_rows = 5 if size == "Small" else 15 if size == "Medium" else 30
                st.session_state.project_data["templates"]["wbs_df"] = pd.DataFrame({
                    "Task ID": [f"1.{i}" for i in range(1, initial_rows+1)],
                    "Task Name": ["Design phase"] + ["Sample task"] * (initial_rows-1),
                    "Start Date": [datetime(2025, 6, 1)] * initial_rows,
                    "End Date": [datetime(2025, 6, 10)] * initial_rows,
                    "Duration (Days)": [10] * initial_rows,
                    "Dependencies": ["None"] * initial_rows
                })
            wbs_df = st.data_editor(st.session_state.project_data["templates"]["wbs_df"], num_rows="dynamic", use_container_width=True)
            st.session_state.project_data["templates"]["wbs_df"] = wbs_df
            if st.button("Save WBS & Generate Gantt"):
                st.success("WBS saved and linked to Gantt chart below.")
        with tab2:
            st.subheader("Gantt Chart")
            if "wbs_df" in st.session_state.project_data["templates"] and not st.session_state.project_data["templates"]["wbs_df"].empty:
                df_gantt = st.session_state.project_data["templates"]["wbs_df"].copy()
                df_gantt["Start Date"] = pd.to_datetime(df_gantt["Start Date"])
                df_gantt["End Date"] = pd.to_datetime(df_gantt["End Date"])
                fig = px.timeline(df_gantt, x_start="Start Date", x_end="End Date", y="Task Name", title="Project Gantt Chart")
                fig.update_yaxes(categoryorder="total ascending")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Build the WBS first to generate the Gantt chart.")
        with tab3:
            st.subheader("Risk Management Plan")
            if "risk_df" not in st.session_state.project_data["templates"]:
                initial_risks = 3 if size == "Small" else 8 if size == "Medium" else 15
                st.session_state.project_data["templates"]["risk_df"] = pd.DataFrame({
                    "Risk ID": [f"R{i}" for i in range(1, initial_risks+1)],
                    "Description": ["Resource shortage"] + ["Sample risk"] * (initial_risks-1),
                    "Probability (1–5)": [3] * initial_risks,
                    "Impact (1–5)": [4] * initial_risks,
                    "Mitigation": ["Reserve backup team"] + ["Mitigation step"] * (initial_risks-1),
                    "Owner": ["PM"] * initial_risks
                })
            risk_df = st.data_editor(st.session_state.project_data["templates"]["risk_df"], num_rows="dynamic", use_container_width=True)
            risk_df["Score (P×I)"] = risk_df["Probability (1–5)"] * risk_df["Impact (1–5)"]
            st.dataframe(risk_df, use_container_width=True)
            st.session_state.project_data["templates"]["risk_df"] = risk_df
        st.subheader("Planning Checklist")
        checklist_items = [item for item in [
            "WBS developed and reviewed",
            "Gantt chart created with dependencies",
            "Budget finalized with contingency",
            "Risk management plan completed",
            "Resource assignments confirmed",
            "Communication plan drafted" if size in ["Medium", "Large"] else None,
            "Procurement plan outlined" if size == "Large" else None,
            "Quality metrics defined" if size in ["Medium", "Large"] else None,
            "PEP drafted and approved" if size == "Large" else None,
            "Plan uploaded to web app"
        ] if item]
        for i, item in enumerate(checklist_items):
            st.session_state.project_data["checklists"]["planning"][i] = st.checkbox(item, value=st.session_state.project_data["checklists"]["planning"][i])
        progress = sum(st.session_state.project_data["checklists"]["planning"]) / len(checklist_items) if checklist_items else 0
        st.progress(progress)
        st.metric("Checklist Completion", f"{int(progress*100)}%")

# EXECUTION PHASE
elif demo_page == "📋 Execution":
    if not st.session_state.project_data.get("size"):
        st.warning("Please complete the Project Classification Wizard first.")
    else:
        size = st.session_state.project_data["size"]
        st.header(f"Execution Phase – {size} Project")
        tab1, tab2, tab3 = st.tabs(["Task Dashboard", "Change Management", "Collaboration Hub"])
        with tab1:
            st.subheader("Task Dashboard")
            if "tasks_df" not in st.session_state.project_data["templates"]:
                initial_tasks = 5 if size == "Small" else 15 if size == "Medium" else 30
                st.session_state.project_data["templates"]["tasks_df"] = pd.DataFrame({
                    "Task ID": [f"T{i}" for i in range(1, initial_tasks+1)],
                    "Task Name": ["Execute design"] + ["Sample task"] * (initial_tasks-1),
                    "Status": ["To Do"] * initial_tasks,
                    "Assigned To": ["Team Member"] * initial_tasks,
                    "Progress (%)": [0] * initial_tasks,
                    "Due Date": [datetime(2025, 6, 15)] * initial_tasks
                })
            tasks_df = st.data_editor(
                st.session_state.project_data["templates"]["tasks_df"],
                num_rows="dynamic",
                use_container_width=True,
                column_config={"Status": st.column_config.SelectboxColumn(options=["To Do", "In Progress", "Done"])}
            )
            st.session_state.project_data["templates"]["tasks_df"] = tasks_df
        with tab2:
            st.subheader("Change Management")
            if "change_df" not in st.session_state.project_data["templates"]:
                st.session_state.project_data["templates"]["change_df"] = pd.DataFrame({
                    "Change ID": ["C1"],
                    "Description": ["Scope adjustment due to client request"],
                    "Requested By": ["Stakeholder"],
                    "Impact": ["Medium"],
                    "Status": ["Pending Approval"],
                    "Date": [datetime.today().strftime("%d/%m/%Y")]
                })
            change_df = st.data_editor(st.session_state.project_data["templates"]["change_df"], num_rows="dynamic", use_container_width=True)
            st.session_state.project_data["templates"]["change_df"] = change_df
            if st.button("Submit Change Request for Approval"):
                st.success("Change request routed to stakeholders with e-signature workflow (demo).")
        with tab3:
            st.subheader("Collaboration Hub")
            st.text_input("Post a message to the team", placeholder="Daily stand-up update...")
            st.button("Send Message")
            st.info("Team messages and file uploads would appear here in real time (simulated for demo).")
        st.subheader("Execution Checklist")
        checklist_items = [item for item in [
            "Tasks assigned and started",
            "Daily/weekly stand-ups scheduled",
            "Deliverables tracked against plan",
            "Change requests logged and approved",
            "Stakeholder updates sent" if size in ["Medium", "Large"] else None,
            "Quality checks performed" if size in ["Medium", "Large"] else None,
            "Procurement contracts signed" if size == "Large" else None,
            "Risk mitigations implemented",
            "Progress reports generated",
            "Web app task statuses updated"
        ] if item]
        for i, item in enumerate(checklist_items):
            st.session_state.project_data["checklists"]["execution"][i] = st.checkbox(item, value=st.session_state.project_data["checklists"]["execution"][i])
        progress = sum(st.session_state.project_data["checklists"]["execution"]) / len(checklist_items) if checklist_items else 0
        st.progress(progress)
        st.metric("Checklist Completion", f"{int(progress*100)}%")

# MONITORING & CONTROLLING PHASE
elif demo_page == "📋 Monitoring & Controlling":
    if not st.session_state.project_data.get("size"):
        st.warning("Please complete the Project Classification Wizard first.")
    else:
        size = st.session_state.project_data["size"]
        st.header(f"Monitoring & Controlling Phase – {size} Project")
        tab1, tab2, tab3 = st.tabs(["Performance Dashboard & EVM", "Risk & Quality Tracker", "KPI Reports"])
        with tab1:
            st.subheader("Performance Dashboard – Earned Value Management (EVM)")
            st.caption("Formulas per PMBOK: SV = EV – PV | CV = EV – AC | CPI = EV / AC | SPI = EV / PV")
            col1, col2, col3 = st.columns(3)
            with col1:
                ev = st.number_input("Earned Value (EV) $", value=45000, step=1000)
            with col2:
                pv = st.number_input("Planned Value (PV) $", value=50000, step=1000)
            with col3:
                ac = st.number_input("Actual Cost (AC) $", value=48000, step=1000)
            sv = ev - pv
            cv = ev - ac
            cpi = ev / ac if ac != 0 else 0
            spi = ev / pv if pv != 0 else 0
            st.metric("Schedule Variance (SV)", f"${sv:,.0f}", "On schedule" if sv >= 0 else "Behind schedule")
            st.metric("Cost Variance (CV)", f"${cv:,.0f}", "Under budget" if cv >= 0 else "Over budget")
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Cost Performance Index (CPI)", f"{cpi:.2f}", "Efficient" if cpi >= 1 else "Inefficient")
            with col_b:
                st.metric("Schedule Performance Index (SPI)", f"{spi:.2f}", "On track" if spi >= 1 else "Delayed")
            fig = px.bar(x=["SV", "CV"], y=[sv, cv], title="Variance Overview", color=["green" if sv >= 0 else "red", "green" if cv >= 0 else "red"])
            st.plotly_chart(fig, use_container_width=True)
        with tab2:
            st.subheader("Risk & Quality Tracker")
            if "risk_df" in st.session_state.project_data["templates"]:
                st.dataframe(st.session_state.project_data["templates"]["risk_df"], use_container_width=True)
            else:
                st.info("Complete Planning phase first to see linked risks.")
            st.checkbox("Quality audits conducted (Medium/Large)", value=True)
        with tab3:
            st.subheader("KPI Reports")
            st.metric("On-Time Delivery Rate", "92%", "↑ 5% from last report")
            st.metric("Budget Variance", "–3%", "Under budget")
        st.subheader("Monitoring & Controlling Checklist")
        checklist_items = [item for item in [
            "Schedule variance reviewed (SV = EV – PV)",
            "Cost variance reviewed (CV = EV – AC)",
            "KPI dashboard updated" if size in ["Medium", "Large"] else None,
            "Risk register reviewed and updated",
            "Quality audits conducted" if size in ["Medium", "Large"] else None,
            "Stakeholder feedback collected",
            "Change requests processed",
            "EVM metrics calculated" if size == "Large" else None,
            "Performance reports shared",
            "Web app alerts actioned"
        ] if item]
        for i, item in enumerate(checklist_items):
            st.session_state.project_data["checklists"]["monitoring"][i] = st.checkbox(item, value=st.session_state.project_data["checklists"]["monitoring"][i])
        progress = sum(st.session_state.project_data["checklists"]["monitoring"]) / len(checklist_items) if checklist_items else 0
        st.progress(progress)
        st.metric("Checklist Completion", f"{int(progress*100)}%")

# CLOSURE PHASE
elif demo_page == "📋 Closure":
    if not st.session_state.project_data.get("size"):
        st.warning("Please complete the Project Classification Wizard first.")
    else:
        size = st.session_state.project_data["size"]
        st.header(f"Closure Phase – {size} Project")
        tab1, tab2 = st.tabs(["Closure Report", "Lessons Learned Report"])
        with tab1:
            st.subheader("Closure Report")
            st.caption("Template 2.8 – Auto-generated from prior phases")
            summary = f"""
            **Project:** {st.session_state.project_data.get('project_name', 'Demo Project')}
            **Size:** {size}
            **Outcome:** All deliverables accepted | Completed {datetime.today().strftime('%d/%m/%Y')}
            **Budget:** {st.session_state.project_data.get('classification', {}).get('budget', 20000)} AUD (5% under)
            **Timeline:** On schedule
            """
            st.markdown(summary)
            st.text_area("Deliverables Status", "All tasks marked Done in Execution phase.")
            st.text_area("Performance Metrics", "On-time delivery: 95% | Budget variance: –5%")
            st.text_area("Stakeholder Acceptance", "All signatures obtained (demo e-signature recorded).")
            if st.button("Generate & Archive Closure Report"):
                st.success("Closure Report archived in Document Management and added to Knowledge Base.")
                st.download_button("Download Closure Report", data=summary, file_name="Closure_Report.md")
        with tab2:
            st.subheader("Lessons Learned Report")
            st.caption("Template 2.9 – Captures insights for continuous improvement")
            st.text_area("Initiation Lessons", "Clearer scope definition would have saved 2 days.")
            st.text_area("Planning Lessons", "More detailed WBS improved task tracking.")
            st.text_area("Execution Lessons", "Daily stand-ups greatly improved coordination.")
            st.text_area("Monitoring Lessons", "Early EVM alerts prevented larger variances.")
            if st.button("Save Lessons & Archive"):
                lesson_entry = {
                    "project": st.session_state.project_data.get("project_name", "Demo"),
                    "date": datetime.today().strftime("%d/%m/%Y"),
                    "size": size,
                    "notes": "Lessons saved from all phases."
                }
                st.session_state.project_data["lessons_learned"].append(lesson_entry)
                st.success("Lessons archived in Knowledge Base and tagged by phase.")
        st.subheader("Closure Checklist")
        checklist_items = [item for item in [
            "All deliverables delivered and accepted",
            "Stakeholder sign-offs obtained",
            "Financials closed and reconciled",
            "Lessons learned documented",
            "Closure report drafted and approved",
            "Assets updated in knowledge base",
            "Team debrief held" if size in ["Medium", "Large"] else None,
            "Post-project evaluation completed" if size == "Large" else None,
            "Documents archived in web app",
            "Project status marked complete"
        ] if item]
        for i, item in enumerate(checklist_items):
            st.session_state.project_data["checklists"]["closure"][i] = st.checkbox(item, value=st.session_state.project_data["checklists"]["closure"][i])
        progress = sum(st.session_state.project_data["checklists"]["closure"]) / len(checklist_items) if checklist_items else 0
        st.progress(progress)
        st.metric("Checklist Completion", f"{int(progress*100)}%")
        if st.button("Mark Project Complete & Archive"):
            st.balloons()
            st.success("🎉 Project successfully closed! All documents and lessons are now available in the Document Library and Knowledge Base.")

# DOCUMENT LIBRARY & TEMPLATES
elif demo_page == "📚 Document Library & Templates":
    st.header("Document Library & Templates")
    st.markdown("**Centralised storage with version control**")
    filter_size = st.selectbox("Filter by project size", ["All", "Small", "Medium", "Large"], index=0)
    search = st.text_input("Search templates", placeholder="e.g. Charter, Risk, Closure")
    docs = [
        {"name": "Project Charter", "size": "All", "phase": "Initiation"},
        {"name": "Stakeholder Register", "size": "All", "phase": "Initiation"},
        {"name": "WBS", "size": "All", "phase": "Planning"},
        {"name": "Gantt Chart", "size": "All", "phase": "Planning"},
        {"name": "Risk Management Plan", "size": "All", "phase": "Planning"},
        {"name": "Closure Report", "size": "All", "phase": "Closure"},
        {"name": "Lessons Learned Report", "size": "All", "phase": "Closure"}
    ]
    filtered = [d for d in docs if (filter_size == "All" or d["size"] == filter_size) and (not search or search.lower() in d["name"].lower())]
    for d in filtered:
        col1, col2 = st.columns([4, 1])
        with col1: st.write(f"**{d['name']}** – {d['phase']} ({d['size']})")
        with col2: 
            if st.button("Download", key=d["name"]):
                st.success(f"{d['name']} downloaded (demo)")

# DASHBOARDS & INSIGHTS
elif demo_page == "📊 Dashboards & Insights":
    st.header("Dashboards & Insights")
    st.markdown("**Real-time KPI tracking and predictive analytics**")
    col1, col2, col3, col4 = st.columns(4)
    with col1: st.metric("On-Time Delivery", "94%", "↑ 4%")
    with col2: st.metric("Budget Adherence", "97%", "Under by $2,300")
    with col3: st.metric("Risk Score", "Low", "3 open risks")
    with col4: st.metric("NPS", "48", "Target 40+")
    st.subheader("AI-Driven Insights (demo)")
    st.info("📍 Predictive alert: Schedule variance on critical path task – recommend resource re-allocation.")
    fig = px.bar(x=["Initiation", "Planning", "Execution", "Monitoring"], y=[100, 95, 92, 98], title="Phase Completion %")
    st.plotly_chart(fig, use_container_width=True)

# KNOWLEDGE BASE
elif demo_page == "📖 Knowledge Base":
    st.header("Knowledge Base")
    st.markdown("**Searchable repository of lessons learned**")
    search_kb = st.text_input("Search lessons", placeholder="e.g. scope, risk, Agile")
    if st.session_state.project_data["lessons_learned"]:
        for lesson in st.session_state.project_data["lessons_learned"]:
            if not search_kb or search_kb.lower() in str(lesson).lower():
                st.write(f"**{lesson['project']}** ({lesson['size']}) – {lesson['date']}")
                st.caption(lesson.get("notes", "No additional notes"))
    else:
        st.info("No lessons yet – complete a Closure Report to populate the Knowledge Base.")

st.sidebar.success("✅ Full single-page demo complete and ready for launch")