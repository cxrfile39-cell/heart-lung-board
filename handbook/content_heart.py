# 內容來源檔（心臟）：每一條 = (文字, "來源代號 來源代號")；純數字為 PMID，W_ 開頭為網頁
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("h-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Heart", [
  T(["Topic", "What is new"], [
   ["Heart failure", "ESC 2026: HFrEF now means LVEF <50%; MRA is class I at any LVEF; GLP-1-based drugs IIa for HFpEF with obesity"],
   ["Definition of MI", "Fifth universal definition (2026): primary, secondary or procedure-related, not types 1–5"],
   ["ACS", "ACC/AHA 2025: non-statin added if LDL-C ≥70 mg/dL; intravascular imaging and complete revascularization recommended"],
   ["Hypertension", "AHA/ACC 2025: PREVENT ≥7.5% triggers drugs at ≥130/80 mm Hg"],
   ["Lipids", "ACC/AHA 2026: LDL-C goals return; Lp(a) once in adulthood"],
   ["Aortic stenosis", "ESC/EACTS 2025: TAVI from age 70 for tricuspid valves; early treatment of asymptomatic severe high-gradient AS is class IIa"],
   ["Pericarditis and myocarditis", "ESC 2025: one combined guideline; IL-1 blockade for refractory pericarditis with raised CRP"],
   ["After AF ablation or stenting", "Trials favor less antithrombotic therapy in selected patients (ALONE-AF, AQUATIC, ADAPT AF-DES)"],
   ["Postoperative AF", "STS 2026: oral amiodarone class I; posterior pericardiotomy IIa"]],
   "W_eschf W_udmi W_acs W_htn W_lipid W_vhd W_myo 40886309 40888725 41211917 42009116"),
 ]),
])

chap("hm-cad", "心內｜冠心病 Coronary artery disease", "Acute coronary syndromes, chronic coronary disease and PCI", [
 ("Fifth Universal Definition of MI (2026)", [
  ("The numbered types 1–5 are replaced by three groups: primary, secondary and procedure-related MI.", "42661425 W_udmi"),
  T(["Group", "Meaning"], [
   ["Primary", "Acute coronary cause: atherothrombosis, dissection, embolism, vasospasm; includes stent thrombosis or graft failure >30 days after revascularization"],
   ["Secondary", "Supply–demand mismatch from another acute illness; needs obstructive coronary disease or a new ischemic wall-motion abnormality"],
   ["Procedure-related", "Within 30 days of a coronary or cardiac procedure; needs an angiographic complication and/or new wall-motion abnormality, not troponin alone"]],
   "W_udmi", "Summarized from a journal feature; check the full document before coding or research use"),
  ("Acute injury means a troponin rise and/or fall with one value above the sex-specific 99th percentile. MINOCA now stands for myocardial injury with non-obstructive coronary arteries and is a working diagnosis.", "W_udmi | W_udmi"),
 ]),
 ("Acute coronary syndromes: guideline essentials (ACC/AHA 2025)", [
  ("Aspirin plus an oral P2Y12 inhibitor for at least 12 months is the default when bleeding risk is not high. Ticagrelor or prasugrel is preferred over clopidogrel in patients undergoing PCI.", "W_acs | W_acs"),
  ("To limit bleeding: give a PPI if GI bleeding risk is present; after ≥1 month of tolerated ticagrelor-based DAPT, ticagrelor alone is an option; if long-term anticoagulation is needed, stop aspirin 1–4 weeks after PCI and keep a P2Y12 inhibitor, preferably clopidogrel.", "W_acs"),
  ("Give a high-intensity statin to all. Add a non-statin agent when LDL-C stays ≥70 mg/dL on maximally tolerated statin; adding one at 55 to <70 mg/dL is reasonable.", "W_acs | W_acs"),
  ("Radial access is preferred, and intravascular imaging is recommended for complex lesions.", "W_acs"),
  ("Complete revascularization is recommended in STEMI and NSTE-ACS. In cardiogenic shock, treat the culprit vessel urgently; routine PCI of non-infarct arteries is not recommended.", "W_acs | W_acs"),
  ("AABB suggests a liberal transfusion threshold (Hb <10 g/dL) in hospitalized acute MI; this is a conditional recommendation on low-certainty evidence.", "40825204"),
  ("The 0/1-h troponin pathway was non-inferior to 0/3 h for 30-day death or new type 1 MI (1.1% vs 1.2%). It did not shorten emergency department stay.", "42667934 | 42667934"),
 ]),
 ("Dropping aspirin: timing matters", [
  T(["Trial", "Population and strategy", "Ischemic endpoint", "Bleeding"], [
   ["Japan 2026", "STEMI; no aspirin from before primary PCI, low-dose prasugrel alone", "11.0% vs 8.5% at 12 mo; not non-inferior", "5.6% vs 8.4%"],
   ["NEO-MINDSET", "ACS after PCI; aspirin stopped within 4 days", "7.0% vs 5.5% at 12 mo; not non-inferior", "2.0% vs 4.9%"],
   ["TARGET-FIRST", "Low-risk MI, early complete revascularization, 1 mo of uneventful DAPT", "2.1% vs 2.2%; non-inferior", "2.6% vs 5.6%"]],
   "42670955 40888723 40888726", "Aspirin-free arm listed first. Endpoint definitions differ between trials"),
  ("A default prasugrel policy did not lower 1-year ischemic events compared with ticagrelor after PCI for ACS (11.1% vs 11.8%).", "42670968"),
 ]),
 ("Revascularization of non-culprit disease", [
  T(["Trial", "Population", "Primary outcome"], [
   ["COMPLETE", "STEMI, multivessel", "CV death or MI 7.8% vs 10.5% at 3 y"],
   ["FIRE", "MI, ≥75 y, physiology-guided", "15.7% vs 21.0% at 1 y"],
   ["SLIM", "NSTEMI, FFR-guided at the index procedure", "5.5% vs 13.6% at 1 y; mainly fewer repeat revascularizations"],
   ["2026 STEMI trial", "Functional angiography vs angiography guidance", "8.9% vs 13.7% at a median of 17.9 mo"]],
   "31475795 37634150 40886310 42670979", "Complete (or physiology-guided) strategy listed first"),
  ("In NSTEMI aged ≥75 years (SENIOR-RITA), routine invasive care did not lower CV death or MI over 4.1 years (25.6% vs 26.3%). Non-fatal MI was less frequent (11.7% vs 15.0%).", "39225274 | 39225274"),
 ]),
 ("Beta-blockers after MI", [
  T(["Trial", "LVEF", "Result"], [
   ["REBOOT", ">40%", "No effect: HR 1.04"],
   ["DANBLOCK–BETAMI", "≥40%", "Fewer events: 14.2% vs 16.3%, HR 0.85; MI 5.0% vs 6.7%"],
   ["REDUCE-AMI", "≥50%", "No effect: 7.9% vs 8.3%"],
   ["ABYSS (interruption)", "Prior MI, median 2.9 y earlier", "Stopping was not non-inferior: 23.8% vs 21.1%"]],
   "40888702 40888716 38587241 39213187", "The trials disagree; all were open label"),
 ]),
 ("Infarct-related cardiogenic shock", [
  ("Microaxial flow pump in STEMI shock (DanGer Shock) lowered 180-day mortality, 45.8% vs 58.5%. Safety events were more frequent (24.0% vs 6.2%), as was renal replacement therapy (41.9% vs 26.7%).", "38587239 | 38587239"),
  ("Routine early VA-ECMO (ECLS-SHOCK) did not lower 30-day mortality, 47.8% vs 49.0%. Moderate or severe bleeding was 23.4% vs 9.6%.", "37634145 | 37634145"),
  ("Colchicine started soon after MI did not lower events over a median of 3 years (9.1% vs 9.3%).", "39555823"),
 ]),
 ("Chronic coronary disease", [
  ("In ISCHEMIA-EXTEND, 11-year all-cause mortality was similar with routine invasive or initial conservative management (25.8% vs 26.9%).", "42998244"),
  ("PCI relieves angina beyond placebo: the ORBITA-2 mean symptom score was 2.9 vs 5.6 in patients off antianginal drugs.", "38015442"),
  ("In LVEF ≤35% with viable myocardium, PCI did not lower death or heart failure hospitalization (REVIVED, 37.2% vs 38.0%).", "36027563"),
  ("Do not add aspirin routinely to oral anticoagulation >6 months after stenting: AQUATIC stopped early for more deaths (13.4% vs 8.4%) and major bleeding was 10.2% vs 3.4%.", "40888725"),
  ("Colchicine 0.5 mg daily lowered events in chronic coronary disease (LoDoCo2, 6.8% vs 9.6%), unlike in acute MI.", "32865380 39555823"),
  ("Angiography-derived FFR was non-inferior to a pressure wire (6.9% vs 7.1% at 1 year). CCTA-guided PCI was non-inferior to IVUS-guided PCI for target-vessel failure (4.1% vs 4.6%).", "41910384 | 42969897"),
  ("The Taiwan 2023 guideline puts risk-factor control first and reserves invasive treatment for refractory symptoms, high ischemic burden, high-risk anatomy or hemodynamically significant lesions.", "36685161"),
 ]),
])

chap("hm-hf", "心內｜心衰竭與心肌病變 Heart failure and cardiomyopathy", "", [
 ("ESC 2026 heart failure guideline: main changes", [
  ("Two phenotypes only: HFrEF is LVEF <50% and HFpEF is LVEF ≥50%. The mildly reduced category is gone.", "W_eschf | W_eschf"),
  ("Care is organized by stage, from A (at risk) to D (advanced). “Acute” heart failure is now called decompensated.", "W_eschf | W_eschf"),
  ("Mineralocorticoid receptor antagonists are class I in chronic heart failure at any LVEF.", "W_eschf"),
  ("Semaglutide or tirzepatide is class IIa in preserved LVEF with obesity.", "W_eschf"),
  ("Recommendations were upgraded for digoxin or digitoxin, durable mechanical support and mitral edge-to-edge repair.", "W_eschf"),
  ("The full guideline has no PubMed abstract; read the original for doses and conditions.", "42661420"),
 ]),
 ("Definition and diagnosis", [
  ("The second universal definition (AHA/ACC/ESC/WHF 2026) drops rigid LVEF cut-offs and groups HF as reduced, preserved or improved EF.", "42366993"),
  ("Taiwan HFpEF algorithm, step 1: symptoms or signs, LVEF ≥50%, raised natriuretic peptide, and objective LA/LV abnormality or raised filling pressure. Step 2, if still uncertain: invasive or non-invasive stress testing.", "38532817 | 38532817"),
 ]),
 ("Drug trials worth remembering", [
  T(["Drug (trial)", "Population", "Primary outcome vs control"], [
   ["Sacubitril/valsartan (PARADIGM-HF)", "LVEF ≤40%", "21.8% vs 26.5%, HR 0.80 (vs enalapril)"],
   ["Dapagliflozin (DAPA-HF)", "LVEF ≤40%", "16.3% vs 21.2%, HR 0.74"],
   ["Empagliflozin (EMPEROR-Preserved)", "LVEF >40%", "13.8% vs 17.1%, HR 0.79"],
   ["Finerenone (FINEARTS-HF)", "LVEF ≥40%", "Total events, rate ratio 0.84"],
   ["Tirzepatide (SUMMIT)", "LVEF ≥50% with obesity", "9.9% vs 15.3%, HR 0.62"],
   ["Digitoxin (DIGIT-HF)", "LVEF ≤40%", "39.5% vs 44.1%, HR 0.82"],
   ["Vericiguat (VICTORIA + VICTOR)", "HFrEF, pooled", "25.9% vs 27.9%, HR 0.91"]],
   "25176015 31535829 34449189 39225278 39555826 40879434 40897188", "Composite endpoints differ between trials"),
  ("IV ferric carboxymaltose in LVEF ≤45% with iron deficiency did not meet its primary endpoints (FAIR-HF2; first event HR 0.79).", "40159390"),
  ("After acute HF admission, rapid up-titration with close follow-up (STRONG-HF) was stopped early because of a greater-than-expected difference in favor of intensive care.", "36356631"),
  ("The Taiwan 2023 consensus covers prioritization, rapid sequencing and in-hospital start of foundational drugs. For HFpEF, the 2024 guideline recommends empagliflozin or dapagliflozin.", "37229331 | 38532817"),
 ]),
 ("Hypertrophic cardiomyopathy", [
  ("AHA/ACC published a 2026 HCM guideline that updates the 2020 recommendations. Its evidence search ran to May 2023, so check newer myosin inhibitor trials separately.", "43191139 | 43191139"),
  ("Obstructive HCM: mavacamten met its functional endpoint in 37% vs 17% (EXPLORER-HCM). As monotherapy, aficamten beat metoprolol for peak VO2, with a difference of 2.3 mL/kg/min (MAPLE-HCM).", "32871100 | 40888697"),
  ("Non-obstructive HCM: aficamten improved KCCQ (difference 3.0 points) and exercise capacity (ACACIA-HCM), whereas mavacamten did not (ODYSSEY-HCM).", "42663312 40888717"),
  ("Sudden death risk is highest in end-stage HCM (EF <50%), with 5-year events of 18.5% in a cohort of 3,611. Five-year events in ACC/AHA 2024 class 1, 2a, 2b and 3 groups were 23.8%, 7.2%, 5.7% and 2.3%.", "40088231 | 40088231"),
 ]),
 ("Transthyretin amyloid cardiomyopathy", [
  T(["Drug", "Mechanism", "Evidence"], [
   ["Tafamidis", "Stabilizer", "All-cause mortality 29.5% vs 42.9% at 30 mo (ATTR-ACT)"],
   ["Acoramidis", "Stabilizer", "Win ratio 1.8 for a hierarchical outcome (ATTRibute-CM)"],
   ["Vutrisiran", "Silencer", "Death or recurrent CV events HR 0.72 (HELIOS-B)"]],
   "30145929 38197816 39213194 41171219", "No head-to-head comparison is shown here"),
  ("For aortic stenosis with ATTR-CM, the ESC Heart Failure Association advises transcatheter valve replacement as the preferred treatment; the evidence is mostly expert opinion and retrospective.", "41055898"),
 ]),
])

chap("hm-ep", "心內｜心律不整與裝置 Arrhythmia and devices", "Atrial fibrillation, ventricular arrhythmia, pacing and ICD", [
 ("Atrial fibrillation: framework (ESC/EACTS 2024)", [
  ("AF-CARE: comorbidity and risk-factor control, avoid stroke, reduce symptoms by rate and rhythm control, then evaluate and reassess.", "39716733"),
  ("Without 3 weeks of effective anticoagulation or TEE exclusion of thrombus, early cardioversion is limited to AF of known duration ≤24 h; the old limit was 48 h.", "39716733"),
  ("Catheter ablation is a first-line rhythm-control option in suitable paroxysmal AF.", "39716733"),
  ("Early rhythm control (AF ≤1 year) lowered cardiovascular events in EAST-AFNET 4: 3.9 vs 5.0 per 100 person-years.", "32865375"),
  ("After cardioversion, about 1 cup a day was linked to less recurrence than abstinence (47% vs 64%).", "41206802"),
 ]),
 ("Anticoagulation decisions", [
  ("Intermediate stroke risk (CHA2DS2-VASc 1 in men, 2 in women): DOAC vs no anticoagulation gave 0.5% vs 1.5% events at 24 months in a Korean trial.", "42663303"),
  ("AF plus a drug-eluting stent ≥1 year old: NOAC alone was better than NOAC plus an antiplatelet drug for net clinical events (9.6% vs 17.2%).", "41211917"),
  T(["Question after ablation", "Trial", "Result"], [
   ["Stop OAC if no recurrence?", "ALONE-AF (mean CHA2DS2-VASc 2.1)", "Stroke, embolism or major bleeding 0.3% vs 2.2% at 2 y, favoring stopping"],
   ["Rivaroxaban or aspirin ≥1 y after success?", "OCEAN", "0.31 vs 0.66 events per 100 patient-years; not significant"],
   ["LAA closure instead of OAC?", "OPTION", "Bleeding 8.5% vs 18.1%; efficacy 5.3% vs 5.8% at 36 mo"]],
   "40886309 41211931 39555822", "Selected patients; discuss with the electrophysiology team"),
 ]),
 ("Ablation technique", [
  ("Pulsed field ablation was non-inferior to cryoballoon in paroxysmal AF; recurrence on continuous monitoring was 37.1% vs 50.7% (SINGLE SHOT CHAMPION).", "40162734"),
  ("The 2026 international statement rates PFA efficacy as comparable to thermal ablation, with advantages in safety and efficiency.", "41968953"),
  ("In persistent AF with low-voltage zones, adding their ablation to pulmonary vein isolation raised 12-month arrhythmia freedom from 37.4% to 67.6% (IDEAL-AF).", "42669133"),
  ("AF with heart failure: ablation lowered death or HF hospitalization in CASTLE-AF (28.5% vs 44.6%). In end-stage HF referred for transplant evaluation, events were 8% vs 30% (CASTLE-HTx, single center).", "29385358 | 37634135"),
 ]),
 ("Ventricular tachycardia and ICD", [
  ("Ischemic cardiomyopathy with VT: first-line ablation beat antiarrhythmic drugs in VANISH2 (50.7% vs 60.6%, HR 0.75).", "39555820"),
  ("LVEF 36–50% with CMR scar: an ICD did not reduce the composite of sudden death or significant ventricular arrhythmia (CMR GUIDE, 7.8% vs 9.2%).", "42663169"),
 ]),
 ("Pacing, CRT and leads", [
  ("ESC issued advice on conduction system pacing in 2025, because left bundle branch area pacing was not covered in its 2021 guideline.", "40159278"),
  ("Targeting the CRT left ventricular lead to the latest electrical activation did not improve outcome (28% vs 26%).", "42673980"),
  ("Lead management: the 2017 HRS consensus was updated in 2026. Canada published a full device guideline in 2026.", "42034327 | 41539743"),
 ]),
])

chap("hm-prev", "心內｜高血壓與血脂 Hypertension and lipids", "", [
 ("Hypertension: thresholds and targets", [
  T(["Source", "Definition", "Start drugs", "Target"], [
   ["AHA/ACC 2025", "Stage 1 130–139/80–89; stage 2 ≥140/90", "≥140/90 for all; ≥130/80 with CVD, stroke, diabetes, CKD or PREVENT ≥7.5%", "<130/80"],
   ["Taiwan 2022 (TSOC/THS)", "≥130/80 on home BP", "See guideline flowcharts", "<130/80 on home BP"]],
   "W_htn 35673334", "mm Hg"),
  ("AHA/ACC 2025, lower-risk adults (PREVENT <7.5%): start drugs if BP stays ≥130/80 after 3–6 months of lifestyle change.", "W_htn"),
  ("Stage 2: start two first-line drugs, ideally in one pill. BP >180/120 without acute organ damage is treated with oral drugs as an outpatient.", "W_htn | W_htn"),
  ("Taiwan uses the 7-2-2 rule for home BP: 7 days, twice daily, 2 readings each time.", "35673334"),
  ("Taiwan 2026 for older adults: 63 recommendations, with targets set by age and comorbidity and deprescribing considered in frailty.", "42926177 42934266"),
 ]),
 ("Hypertension: evidence", [
  ("STEP (Chinese patients aged 60–80): SBP target 110 to <130 vs 130 to <150 lowered events, 3.5% vs 4.6%.", "34491661"),
  ("BPROAD (type 2 diabetes): SBP target <120 gave 1.65 vs 2.09 major CV events per 100 person-years.", "39555827"),
  ("Baxdrostat, an aldosterone synthase inhibitor, lowered seated SBP by 8.7 mm Hg (1 mg) and 9.8 mm Hg (2 mg) beyond placebo. In resistant hypertension, 24-h ambulatory SBP changed by −16.6 vs −2.6 mm Hg.", "40888730 | 41794437"),
 ]),
 ("Primary prevention", [
  ("ACC/AHA 2026 replaces the 2019 primary prevention guideline and covers children to older adults.", "43170459"),
  ("AHA/ACC/ADA/ASN 2026 is a guideline on cardiovascular-kidney-metabolic syndrome; it replaces the 2013 obesity guideline.", "42263157"),
 ]),
 ("Lipids", [
  ("ACC/AHA 2026 brings back LDL-C goals: <100 mg/dL for borderline or intermediate 10-year PREVENT-ASCVD risk and <70 mg/dL for high risk (≥10%).", "W_lipid"),
  ("It also recommends measuring Lp(a) at least once in adulthood.", "W_lipid"),
  ("The guideline replaces the 2018 cholesterol guideline and covers hypertriglyceridemia and Lp(a).", "41824590"),
  ("ESC/EAS 2025 focused update: risk is estimated with SCORE2 and SCORE2-OP instead of SCORE.", "41785983"),
  ("Evolocumab in primary prevention (atherosclerosis or diabetes, no prior MI or stroke) lowered 5-year 3-point MACE to 6.2% from 8.0%. The benefit was also seen in diabetes without known significant atherosclerosis (5.0% vs 7.1%).", "41211925 | 41903215"),
  ("Bempedoic acid lowered MACE in statin-intolerant patients (11.7% vs 13.3%).", "36876740"),
  ("Taiwan's 2022 primary prevention guideline sets LDL-C targets by risk level.", "35715290"),
 ]),
])

chap("hm-inf", "心內｜心內膜炎、心肌心包炎與腫瘤心臟 Endocarditis, myopericarditis, cardio-oncology", "", [
 ("Infective endocarditis", [
  ("Stable left-sided endocarditis can switch to partial oral antibiotics after an initial IV phase: composite outcome 9.0% oral vs 12.1% IV (POET).", "30152252"),
  ("Surgical points from the ESC 2023 guideline: manage complicated cases with an endocarditis team, remove the whole system in device-related infection, and consider oral step-down only after adequate IV therapy (>7 days after surgery).", "40608489"),
  ("AHA published a statement on blood culture-negative endocarditis in 2025 and a full endocarditis update in 2026. The update covers percutaneous aspiration of right-sided vegetations in selected patients.", "40094211 42708190 | 42708190"),
 ]),
 ("Pericarditis", [
  ("Diagnosis (ESC 2025): typical chest pain plus at least one of rub, ECG change, raised CRP, effusion or CMR findings.", "W_myo"),
  ("First line is aspirin or an NSAID plus colchicine for at least 3–6 months.", "W_myo"),
  ("Colchicine cut incessant or recurrent pericarditis from 37.5% to 16.7% (ICAP; NNT 4).", "23992557"),
  ("IL-1 blockade is used for refractory recurrence with raised CRP. In small withdrawal trials, recurrence was 18.2% vs 90% with anakinra (AIRTRIP), and rilonacept also lowered recurrence (RHAPSODY).", "W_myo | 27825009 33200890"),
 ]),
 ("Myocarditis", [
  ("ESC 2025 groups myocarditis and pericarditis as inflammatory myopericardial syndrome.", "W_escmyo"),
  ("CMR diagnosis needs one T1-based and one T2-based abnormality. Biopsy is strongly advised for acute heart failure or cardiogenic shock.", "W_myo | W_myo"),
  ("Restrict exercise for 1 month at first, then individualize.", "W_myo"),
  ("For rhythm disorders, EHRA/HFA 2026 stages care by phase: treat inflammation in the hot phase, and use drugs, devices or ablation for scar-related arrhythmia later.", "42663246"),
 ]),
 ("Cardio-oncology", [
  ("Checkpoint inhibitor myocarditis ranges from isolated troponin rise to fulminant disease. Ischemic heart disease is the main differential diagnosis.", "41231466 | 41231466"),
  ("A normal CMR alone does not exclude ICI myocarditis and should not delay treatment (SCMR).", "42906855"),
  ("In a registry quoted by SCMR (103 patients with ICI myocarditis), 61% had LVEF ≥50%.", "42906855"),
 ]),
])

chap("hs-cabg", "心外｜冠狀動脈繞道 CABG", "", [
 ("CABG or PCI", [
  T(["Trial", "Population", "PCI vs CABG"], [
   ["FAME 3, 1 y", "Three-vessel disease, FFR-guided PCI", "Death, MI, stroke or repeat revascularization 10.6% vs 6.9%; PCI not non-inferior"],
   ["FAME 3, 5 y", "Same", "Death, stroke or MI 16% vs 14%, not significant; MI and repeat revascularization higher after PCI"],
   ["SYNTAXES, 10 y", "Three-vessel subgroup", "All-cause death 28% vs 21%"],
   ["SYNTAXES, 10 y", "Left main subgroup", "All-cause death 27% vs 28%"]],
   "34735046 40174598 31488373", "SYNTAX used first-generation paclitaxel-eluting stents"),
  ("LVEF ≤35%: CABG plus medical therapy lowered 10-year death from any cause compared with medical therapy alone (STICHES, 58.9% vs 66.1%).", "27040723"),
 ]),
 ("Technique", [
  ("Off-pump and on-pump CABG had similar 5-year outcomes (CORONARY, 23.1% vs 23.6%).", "27771985"),
  ("Bilateral internal thoracic arteries did not lower 10-year mortality vs a single graft (ART, 20.3% vs 21.2%). Crossover was notable: 13.9% of the bilateral group received a single graft, and 21.8% of the single group also had a radial artery.", "30699314 | 30699314"),
  ("Endoscopic and open vein harvesting had similar major cardiac events (REGROUP, 13.9% vs 15.5%).", "30417737"),
  ("Small-thoracotomy multivessel CABG gave better physical recovery at 1 month (SF-36 PCS 45.1 vs 42.2) in 170 selected patients treated by experienced teams.", "42537680"),
  ("At valve surgery, angiography-derived FFR guidance cut concomitant CABG from 98% to 56% and lowered perioperative events (FAVOR IV-QVAS).", "41864747"),
 ]),
 ("Antithrombotic and lipid therapy after CABG", [
  ("Aspirin remains the usual agent; more intensive regimens may help higher-risk patients but raise bleeding (ESC/EACTS consensus).", "40884067"),
  ("Vein graft patency at 1 year was 88.7% with ticagrelor plus aspirin, 82.8% with ticagrelor and 76.5% with aspirin (DACAB).", "29710164"),
  ("After CABG for ACS, adding ticagrelor to aspirin did not reduce clinical events (TACSI, 4.8% vs 4.6%). Net adverse events were higher (9.1% vs 6.4%).", "40888737 | 40888737"),
  ("Evolocumab lowered LDL-C by 48.4% but did not reduce vein graft disease at 24 months (NEWTON-CABG, 21.7% vs 19.7%).", "40907505"),
  ("High-intensity statin therapy with ≥50% LDL-C reduction is still the guideline aim after CABG.", "39412205"),
 ]),
])

chap("hs-valve", "心外｜主動脈瓣、二尖瓣與三尖瓣 Valve surgery and intervention", "", [
 ("Aortic stenosis: who gets what (ESC/EACTS 2025)", [
  ("TAVI is recommended from age 70 when the valve is tricuspid and anatomy is suitable, whatever the surgical risk. Surgery stays central for younger low-risk patients and for bicuspid anatomy.", "W_vhd | W_vhd"),
  ("Early treatment of asymptomatic severe high-gradient AS is a new class IIa recommendation.", "W_vhd"),
  T(["Trial", "Comparison", "Result"], [
   ["PARTNER 3, low risk", "TAVR vs surgery", "8.5% vs 15.1% at 1 y; 34.6% vs 37.2% at 7 y (no significant difference)"],
   ["Evolut Low Risk", "TAVR vs surgery", "Death or disabling stroke 5.3% vs 6.7% at 24 mo; non-inferior"],
   ["EARLY TAVR, asymptomatic", "Early TAVR vs surveillance", "26.8% vs 45.3%"],
   ["RECOVERY, asymptomatic very severe", "Early surgery vs conservative", "3% vs 24% at 10 y; all-cause death 15% vs 32%"],
   ["SMART, annulus ≤430 mm²", "Self-expanding vs balloon-expandable", "Clinical outcome 9.4% vs 10.6%; less valve dysfunction with self-expanding"]],
   "30883058 41144631 30883053 39466903 41880613 38587261", "RECOVERY enrolled 145 patients"),
 ]),
 ("Small aortic root", [
  ("AATS/STS 2026 issued 13 statements on the small aortic root: valve choice, root enlargement or replacement, transcatheter options and reoperation. The aim is to avoid significant prosthesis–patient mismatch.", "43130529 | 43130529"),
 ]),
 ("TAVI: coronary disease and adjuncts", [
  ("PCI in patients with FFR ≤0.80 or severe stenosis lowered events over 2 years (NOTION-3, 26% vs 36%).", "39216095"),
  ("TAVI before PCI was non-inferior to PCI before TAVI at 1 year (22.2% vs 24.2%).", "42670987"),
  ("In patients ≥70 years with AS and complex coronary disease, FFR-guided PCI plus TAVI had fewer events than SAVR plus CABG (TCW, 4% vs 23%; 172 patients).", "39644913"),
  ("Routine cerebral embolic protection did not lower stroke within 72 h (BHF PROTECT-TAVI, 2.1% vs 2.2%).", "40162661"),
  ("Dapagliflozin after TAVI lowered death or worsening HF in high-risk patients (DapaTAVI, 15.0% vs 20.1%).", "40162639"),
  ("NOAC alone lowered leaflet thrombosis on CT vs aspirin alone (16.2% vs 28.6%); the safety endpoint was non-inferior (ACASA-TAVI).", "42669043"),
 ]),
 ("Mitral valve", [
  ("ESC/EACTS 2025: early repair for asymptomatic severe primary MR in defined patients is a new class I recommendation. TEER for symptomatic severe secondary MR with LVEF <50% that meets specific criteria is class I.", "W_vhd | W_vhd"),
  ("COAPT at 5 years: death 57.3% vs 67.2%, and annual HF hospitalization 33.1% vs 57.2%.", "36876756"),
  ("In secondary MR, TEER was non-inferior to surgery at 1 year (MATTERHORN, 16.7% vs 22.5%; 210 patients).", "39216093"),
  ("Pooled patient-level data from three trials gave HR 0.72 for death or first HF hospitalization, with high heterogeneity between trials.", "41549691"),
  ("Mitral annular calcification: AATS issued 33 recommendations covering surgery, hybrid and transcatheter options.", "40324748"),
 ]),
 ("Tricuspid valve", [
  ("TRILUMINATE: TEER favored on win ratio (1.48), driven by quality of life; death, tricuspid surgery and HF hospitalization did not differ clearly.", "36876753"),
  ("A 2026 trial in patients at higher HF risk (mean age 80 years) showed 3-year freedom from death or HF hospitalization of 52.4% with repair vs 21.0% with medical therapy.", "42670975"),
  ("In the EuroTR registry, severe LV or RV dysfunction or precapillary pulmonary hypertension predicted worse 1-year HF-free survival, but symptoms still improved.", "41954543"),
 ]),
])

chap("hs-aorta", "心外｜主動脈與先天性心臟病 Aorta and adult congenital heart disease", "", [
 ("Ascending aorta: surgical thresholds (ESC 2024)", [
  T(["Situation", "Diameter", "Class"], [
   ["Tricuspid or bicuspid valve", "≥55 mm", "I"],
   ["Bicuspid valve, root phenotype", ">50 mm", "I"],
   ["Tricuspid valve, low surgical risk", ">52 mm", "IIa"]],
   "39764064", "From a published commentary on the ESC guideline"),
  ("In 1,582 patients with bicuspid valves and an aorta ≥40 mm, root dilation more than doubled dissection risk. Risk inflected at 45 mm (root) and 50 mm (ascending); this is retrospective evidence.", "40479495 | 40479495"),
 ]),
 ("Acute aortic syndrome", [
  ("ESC 2024 adopts the TEM classification: type of syndrome, entry tear site and malperfusion.", "39764064"),
  ("ECG-gated contrast CT from neck to pelvis is the first-line imaging test.", "39764064"),
  ("Type B dissection: endovascular repair is class I when complicated and class IIa in the subacute phase when uncomplicated, if anatomy is favorable.", "39764064"),
  ("Blunt thoracic aortic injury has a focused SVS guideline update (2026).", "41874481"),
  ("ESVS 2026 has 129 recommendations on descending and thoraco-abdominal disease, including blunt injury.", "41448425"),
  ("Penetrating ulcer: in pooled series, symptoms, ascending location and larger diameter were associated with mortality. TEVAR was the most common treatment (67.3%).", "41682880 | 41682880"),
 ]),
 ("Adult congenital heart disease", [
  ("ACC/AHA 2025 replaces the 2018 guideline and stresses care at, or with, a specialized center.", "41411480 W_achd"),
  ("Most pregnant patients can deliver vaginally after risk assessment. In complex disease with atrial arrhythmia, rhythm control is generally preferred.", "W_achd | W_achd"),
  ("Fontan circulation: yearly imaging and blood tests for heart and liver. European centers use ultrasound first and elastography most often to assess fibrosis.", "W_achd | 41455559"),
  ("Ebstein anomaly (AATS): operate for symptoms, reduced exercise capacity or cyanosis. In asymptomatic patients, consider surgery with severe TR, moderate RV enlargement and favorable anatomy.", "40317284 | 40317284"),
  ("Repaired tetralogy: a 2026 STS-led consensus sets out timing and options for pulmonary valve replacement in children.", "42031156"),
 ]),
])

chap("hs-mcs", "心外｜移植、心室輔助與 ECMO Transplant, LVAD and ECMO", "", [
 ("LVAD and transplantation", [
  ("Fully magnetically levitated LVAD: survival free of disabling stroke or reoperation at 2 years was 76.9% vs 64.8% with an axial-flow pump (MOMENTUM 3).", "30883052"),
  ("Hearts donated after circulatory death gave 6-month survival of 94% vs 90% with brain-death donors (risk-adjusted, non-inferior).", "37285526"),
  ("ISHLT has reviewed the definition and grading of primary graft dysfunction. For antibody-mediated rejection, donor-specific antibodies and molecular tests now support histology.", "41823895 | 40848703"),
 ]),
 ("Cardiogenic shock (French expert guideline 2026)", [
  ("Norepinephrine is the first-line vasopressor. Do not use dopamine unless nothing else is available.", "41994317 | 41994317"),
  ("Dobutamine or milrinone is the first-line inotrope.", "41994317"),
  ("Consider transfusion when Hb is <8 g/dL. Compare AABB for acute MI, which suggests <10 g/dL.", "41994317 | 40825204"),
  ("Stop chronic HF drugs at diagnosis and restart them after shock resolves, before discharge.", "41994317"),
  ("VA-ECMO is not routine in infarct-related shock; use it in selected deteriorating patients after shock-team discussion.", "41994317"),
 ]),
 ("ECMO practice", [
  ("Suspected arrest on ECMO (British guideline): unresponsive or not breathing normally, plus confirmed MAP <30 mm Hg. Split into patient and device teams under one leader.", "41051555 | 41051555"),
  ("Cannula-site infection needs a pathogen on local sampling plus purulent discharge or local inflammation.", "41504890"),
  ("Prehospital ECPR in patients aged ≤50 years was associated with better survival to discharge (40% vs 20%) in a non-randomized Dutch study.", "43001740"),
  ("Planned temporary support before high-risk cardiac surgery is covered by an EACTS consensus; long-term data and device criteria are still lacking.", "41063414"),
 ]),
])

chap("hs-peri", "心外｜心臟手術圍術期 Perioperative care in cardiac surgery", "", [
 ("Postoperative atrial fibrillation (STS 2026)", [
  T(["Class", "Recommendation"], [
   ["I", "Perioperative oral amiodarone; cardioversion for hemodynamic instability"],
   ["IIa", "Posterior pericardiotomy; perioperative beta-blocker"]],
   "42009116", "15 recommendations in total: 8 are class IIb and 3 are class III"),
  ("Closing the left atrial appendage during cardiac surgery in AF lowered stroke or embolism (LAAOS III, 4.8% vs 7.0%). Most patients stayed on anticoagulation.", "33999547 | 33999547"),
 ]),
 ("Blood management", [
  ("Up to half of patients are anemic before cardiac surgery; iron deficiency is the most common modifiable cause.", "42324995"),
  ("PCC beat frozen plasma for coagulopathic bleeding (effective hemostasis 77.9% vs 60.4%) with fewer transfusions (FARES-II).", "40156829"),
  ("Acute normovolemic hemodilution did not reduce red-cell transfusion (27.3% vs 29.2%).", "40503713"),
  ("Cold-stored platelets were non-inferior to room-temperature platelets for hemostasis (CHIPS).", "42606886"),
 ]),
 ("Direct oral anticoagulants and delirium", [
  ("SCA/STS 2026 covers DOAC cessation, monitoring, bridging, reversal and restart around cardiac surgery.", "41609547"),
  ("Delirium follows 14% to more than 50% of cardiac operations. The 2026 consensus recommends preoperative cognitive (MoCA) and frailty screening and opioid-sparing multimodal analgesia.", "43057642 | 43057642"),
 ]),
 ("Kidney protection and bypass", [
  ("Amino acid infusion lowered acute kidney injury (PROTECTION, 26.9% vs 31.7%). The EACTS bypass guideline says it should be considered (class IIa).", "38865168 | 39955230"),
  ("Do not routinely push MAP up with vasoconstrictors on bypass to prevent kidney injury, and do not raise MAP above 80 mm Hg with vasopressors (class III).", "39955230"),
 ]),
 ("Heparin-induced thrombocytopenia", [
  ("AATS 2026: combine the 4Ts score, platelet pattern over time, and immunoassay plus functional testing.", "42092507"),
  ("With negative functional assays, brief intraoperative heparin re-exposure carries a low recurrence risk if platelets are monitored afterwards (ISTH).", "42248416"),
 ]),
 ("Patients having non-cardiac surgery", [
  ("AHA/ACC reaffirmed the 2024 perioperative guideline in September 2026 without changing its recommendations.", "W_nca"),
  ("In high-cardiac-risk vascular or general surgery, liberal vs restrictive transfusion gave similar 90-day outcomes (TOP, 9.1% vs 10.1%).", "41205227"),
 ]),
])

chap("hr-ct", "心臟放射｜冠脈 CT 與鈣化分數 Coronary CT and calcium", "", [
 ("CAD-RADS 2.0", [
  T(["Category", "Maximal stenosis"], [
   ["0", "No plaque or stenosis"], ["1", "1–24%"], ["2", "25–49%"], ["3", "50–69%"], ["4A", "70–99% in one or two vessels"], ["4B", "Left main ≥50% or three-vessel disease"], ["5", "Total occlusion"]],
   "36339062", "Graded on the worst stenosis per patient; add P1–P4 for plaque burden"),
  ("Modifiers are written in this order: N (non-diagnostic), HRP (high-risk plaque), I (ischemia), S (stent), G (graft), E (exception).", "36339062"),
  ("HRP needs ≥2 of: spotty calcification, attenuation <30 HU, remodeling ratio >1.1, napkin-ring sign.", "36339062"),
  ("CT-FFR: ≤0.75 is I+, 0.76–0.80 is borderline, >0.80 is I−.", "36339062"),
 ]),
 ("Does coronary CT change outcome?", [
  ("Stable chest pain: yes. SCOT-HEART 10-year coronary death or MI was 6.6% vs 8.2%.", "39863372"),
  ("Emergency department, MI ruled out but intermediate troponin: no. TARGET-CTCA gave 7.1% vs 7.3% over a median of 3 years.", "42670980"),
  ("Before valve surgery, pooled sensitivity was 91% and NPV 95%. In TAVI candidates, sensitivity was 94.0% but specificity only 72.4%.", "41213825 | 39738560"),
 ]),
 ("Quantitative plaque analysis", [
  ("ACC (2025) gives guidance on clinical use, reporting and serial imaging with quantitative coronary plaque analysis.", "41405512"),
 ]),
 ("Coronary calcium", [
  ("Adding CAC to PREVENT-ASCVD raised the C statistic by 0.02 and net reclassification by 0.095 (MESA).", "42647022"),
  ("CAC discriminated coronary risk better than a polygenic score (C statistic 0.76 vs 0.69 in MESA).", "37219552"),
  ("In relatives of patients with premature CAD and a score of 1–399, score-guided prevention slowed plaque progression at 3 years (CAUGHT-CAD).", "40042839"),
 ]),
])

chap("hr-cmr", "心臟放射｜心臟 MRI、心肌病變與核醫 CMR, cardiomyopathy and nuclear imaging", "", [
 ("CMR", [
  ("Use the 2025 SCMR reference values for chambers, T1 and T2; several are split by age and ethnicity.", "39914499"),
  ("Lake Louise: one T2-based plus one T1-based marker. Pooled native T1: sensitivity 83%, specificity 86%; T2 mapping: 81% and 86%; ECV: 71% and 81%.", "42906855 | 40462222"),
  ("Suspected cardiac sarcoidosis: the high-risk CMR phenotype had 24.0% ventricular arrhythmia events at 5 years vs 0.7% in the low-risk phenotype.", "40400457"),
  ("Iron overload: include T2* imaging (SCMR cardio-oncology consensus).", "42906855"),
 ]),
 ("Genetic cardiomyopathies and cardiac masses", [
  ("ASE 2026 covers multimodality imaging of genetic cardiomyopathies, including HCM, Fabry disease and variant ATTR amyloidosis.", "43132478"),
  ("Suspected cardiac mass, first test (ACR): transthoracic echo, cardiac MRI without and with contrast, and contrast cardiac CT are all usually appropriate.", "41721806"),
 ]),
 ("Amyloidosis", [
  ("Bone scintigraphy: best pooled sensitivity 0.93 (99mTc-DPD) and best specificity 1.00 (99mTc-HMDP). CMR was 0.83 and 0.53 in the same meta-analysis.", "41159134 | 41159134"),
  ("Visual uptake grade was not prognostic, but high semiquantitative uptake was (HR 2.27 for death).", "39086069"),
 ]),
 ("Perfusion and infection imaging", [
  ("ASNC/SNMMI 2026 standardizes PET perfusion protocols; interpretation will be a separate guideline.", "43126707"),
  ("F-18 flurpiridaz PET now has its own multi-society procedure standard.", "41086188"),
  ("SPECT for endocarditis: sensitivity 75.8%, specificity 87.4%. Labeled white-cell SPECT for device infection: 82.9% and 91.4%.", "41187698 | 41187698"),
 ]),
])

chap("hr-valve", "心臟放射｜瓣膜、主動脈影像與心臟超音波 Valve, aortic imaging and echo", "", [
 ("Valve imaging", [
  ("CT is recommended to find the cause of prosthetic valve dysfunction, with set protocols and reporting (SCCT-led consensus 2025).", "40526484"),
  ("Leaflet thickening (HALT) was found in 11.0% after TAVR. It was linked to valve type and less often seen with anticoagulation, with a small gradient rise but no clear excess of major events.", "42816231 | 42816231"),
  ("Moderate or severe paravalvular leak was more common after balloon-expandable TAVR than surgery at 1 year (2.8% vs 0.5%).", "43247978"),
  ("Aortic regurgitation: vena contracta width, jet width and LV end-diastolic volume index agreed best with CMR.", "39545892"),
  ("Closure of ASD or PFO: ICE had fewer major complications than TEE guidance (RR 0.77).", "42599761"),
 ]),
 ("Aortic imaging", [
  ("AI on non-contrast CT detected dissection with sensitivity 0.91 and specificity 0.90, but the certainty was low. Treat it as triage support.", "42679415 | 42679415"),
  ("3D ultrasound for AAA differed from CT by a mean of 0.45 mm.", "41724429"),
  ("Follow-up imaging after dissection or thoracic aneurysm is often missed in practice.", "42722267"),
 ]),
 ("Echocardiography", [
  ("ASE 2025 updated diastolic function and left atrial pressure estimation, including HFpEF.", "40617625"),
  ("Right heart: pulmonary hypertension is now mPAP >20 mm Hg.", "40044341"),
  ("AHA reviewed strain imaging for heart failure, cardiomyopathy, ischemia, valve disease and cardio-oncology. ASE published guidance on recognizing artifacts.", "40765507 | 42070896"),
 ]),
 ("AI", [
  ("A seven-society statement rates cardiac CT and MRI AI tools by technology readiness level (1–9) to show how close each is to clinical use.", "39873607"),
 ]),
])
