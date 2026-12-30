# 內容來源檔（肺臟）：格式同 content_heart.py
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("l-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Lung", [
  T(["Topic", "What is new"], [
   ["Asthma relievers", "ATS 2026: strong recommendation for ICS-containing relievers over SABA alone"],
   ["COPD", "GOLD 2026: one moderate exacerbation puts a patient in group E"],
   ["Pulmonary embolism", "AHA/ACC 2026: clinical categories A–E; reduced-dose systemic lysis failed in PEITHO-3, catheter lysis trials were positive"],
   ["PAH", "ERS 2026: add sotatercept unless risk is low"],
   ["Acute respiratory failure", "ATS 2026: high flow is a strong recommendation for hypoxemia, NIV for hypercapnia"],
   ["ILD", "ERS/ATS 2025 classification with new names; ILA definition updated"],
   ["Pneumonia", "ATS and IDSA disagree on antibiotics when a virus is found"],
   ["TB", "4-month rifapentine–moxifloxacin regimen; all-oral regimens for resistant TB"],
   ["Early lung cancer", "Sublobar resection accepted for selected tumors ≤2 cm; 5-year survival gain with neoadjuvant or perioperative immunotherapy"],
   ["Staging", "TNM ninth edition: N2a and N2b"],
   ["Nodule biopsy", "Navigational bronchoscopy matches needle biopsy with less pneumothorax"]],
   "42974958 41806208 W_pe 43186684 41910345 42678032 42705705 42371750 40774805 40387336 41340493 40693952 35461558 36780674 40454642 42628840 37866624 40387025"),
 ]),
])

chap("lm-air", "胸內｜氣喘與 COPD Asthma and COPD", "", [
 ("Asthma: relievers", [
  ("GINA recommends against SABA-only treatment in adults and adolescents. ICS–formoterol as reliever (Track 1) is preferred.", "W_gina21 | W_gina"),
  T(["Severity (NAEPP steps)", "ATS 2026 recommendation", "Strength"], [
   ["Steps 1–2", "As-needed ICS–formoterol or ICS–SABA rather than SABA alone", "Strong"],
   ["Steps 1–2", "As-needed ICS combination rather than daily ICS plus SABA", "Conditional"],
   ["Steps 3–5", "ICS–formoterol maintenance-and-reliever therapy rather than ICS–LABA plus SABA", "Strong"],
   ["Steps 3–5, already on ICS–LABA", "ICS + SABA reliever rather than SABA", "Conditional"]],
   "42974958", "Adolescents and adults"),
  T(["Trial", "Comparison", "Severe exacerbations"], [
   ["SYGMA 2", "As-needed budesonide–formoterol vs daily budesonide", "0.11 vs 0.12 per year; non-inferior"],
   ["MANDALA", "Albuterol–budesonide 180/160 µg vs albuterol", "HR 0.74"],
   ["BATURA, mild asthma", "Albuterol–budesonide vs albuterol", "5.1% vs 9.1%"],
   ["CARE, age 5–15 y", "Budesonide–formoterol vs salbutamol (all attacks)", "0.23 vs 0.41 per year"]],
   "29768147 35569035 40388330 41033330"),
 ]),
 ("Asthma: severe disease", [
  ("CHEST 2026: choose a biologic by exacerbation frequency, lung function, oral steroid use, biomarkers and comorbidities.", "41005695"),
  ("Tezepelumab lowered exacerbations (0.93 vs 2.10 per year), including when eosinophils were <300/µL (1.02 vs 1.73).", "33979488"),
  ("Depemokimab, given every 6 months, lowered exacerbations in eosinophilic asthma (rate ratio 0.42 and 0.52 in two trials).", "39248309"),
  ("Tezepelumab also helped reduce oral steroid dose (SUNRISE, odds ratio 2.93); the trial ended early.", "42150582"),
 ]),
 ("COPD: diagnosis and grouping", [
  ("GOLD: pre-bronchodilator spirometry can rule out COPD; use post-bronchodilator FEV1/FVC <0.7 to confirm it. Repeat values close to the threshold.", "39638416 | 39638416"),
  ("GOLD 2026: a single moderate or severe exacerbation in the past year is enough for group E.", "41806208"),
  ("Blood eosinophils ≥300/µL predict exacerbation risk and ICS benefit. Take two or three readings when stable, because values vary.", "41806208 | 41806208"),
  ("The GOLD 2027 report is out (Lancet Respir Med, November 2026) but has no PubMed abstract; check it for changes.", "43063959"),
 ]),
 ("COPD: treatment", [
  T(["Treatment", "Population", "Moderate or severe exacerbations per year"], [
   ["Triple therapy (ETHOS)", "Moderate to very severe, prior exacerbation", "1.08 vs 1.42 (LAMA–LABA) and 1.24 (ICS–LABA)"],
   ["Dupilumab (BOREAS)", "Eosinophils ≥300/µL", "0.78 vs 1.10"],
   ["Dupilumab (NOTUS)", "Eosinophils ≥300/µL", "0.86 vs 1.30"],
   ["Mepolizumab (MATINEE)", "Eosinophils ≥300/µL on triple therapy", "0.80 vs 1.01"]],
   "32579807 37272521 38767614 40305712"),
  ("Home NIV plus oxygen, started 2–4 weeks after an acute episode with persistent PaCO2 >53 mm Hg, prolonged time to readmission or death (median 4.3 vs 1.4 months).", "28528348"),
  ("The Japanese 2026 guideline adds CT mucus plugging as an independent prognostic factor and stresses cardiovascular risk after exacerbations.", "42447589"),
 ]),
])

chap("lm-ild", "胸內｜間質性肺病 Interstitial lung disease", "", [
 ("Classification (ERS/ATS 2025)", [
  ("The classification now includes secondary causes and separates interstitial from alveolar filling disorders. Interstitial patterns are split into fibrotic and non-fibrotic.", "40774805 | 40774805"),
  ("New names: bronchiolocentric interstitial pneumonia (added), idiopathic diffuse alveolar damage (was AIP), alveolar macrophage pneumonia (was DIP). State diagnostic confidence in the report.", "40774805 | 40774805 42808894"),
 ]),
 ("Fibrosis drugs", [
  T(["Drug", "Population", "FVC change at 52 weeks vs placebo"], [
   ["Nintedanib (INPULSIS-1 and -2)", "IPF", "−114.7 vs −239.9 and −113.6 vs −207.3 mL/year"],
   ["Nintedanib (INBUILD)", "Progressive fibrosing ILD", "−80.8 vs −187.8 mL/year"],
   ["Nerandomilast 18 mg", "IPF", "−114.7 vs −183.5 mL"],
   ["Nerandomilast 18 mg", "Progressive pulmonary fibrosis", "−98.6 vs −165.8 mL"],
   ["Inhaled treprostinil (TETON-2)", "IPF", "−49.9 vs −136.4 mL (median)"],
   ["Inhaled treprostinil (TETON-1)", "IPF", "−43.3 vs −196.2 mL (median)"]],
   "24836310 31566307 40387033 40388329 41812190 42149993", "Different populations and background therapy; do not compare drugs across rows"),
  ("Pirfenidone cut the proportion with a ≥10-point FVC decline or death by 47.9% in ASCEND.", "24836312"),
 ]),
 ("Connective tissue disease ILD (ERS/EULAR)", [
  ("Screen with HRCT. Lung function tests or lung ultrasound should not replace it.", "40907995 | 40907995"),
  ("Repeat lung function every 3–6 months in the first years, then at least every 6–12 months. Repeat HRCT after 1–2 years, or 3–6 months in myositis ILD.", "40907995 | 40907995"),
  ("Early diffuse systemic sclerosis with raised inflammatory markers: tocilizumab is strongly recommended. Myositis ILD: immunosuppression is strongly recommended despite very low certainty.", "40907995 | 40907995"),
 ]),
 ("Other ILD points", [
  ("Pulmonary sarcoidosis: first-line methotrexate was non-inferior to prednisone for FVC at 24 weeks (PREDMETH).", "40387020"),
  ("Ambulatory oxygen did not raise daily steps in fibrotic ILD with exertional hypoxemia (PFOX).", "41765033"),
  ("IPF with lung cancer (ERS 2026): resect early disease in fit patients. Avoid concurrent chemoradiotherapy in locally advanced disease because acute exacerbation is very common.", "43057869 | 43057869"),
 ]),
])

chap("lm-inf", "胸內｜肺炎、支氣管擴張、結核與 NTM Pneumonia, bronchiectasis, TB and NTM", "", [
 ("Community-acquired pneumonia", [
  ("ATS and IDSA disagree. ATS stresses that bacterial co-infection is common when a virus is found, while IDSA says most patients have none and that a brief wait before antibiotics is safe in non-severe illness.", "40679934 41340493 | 41340493"),
  ("Hydrocortisone in severe ICU pneumonia lowered 28-day death, 6.2% vs 11.9% (CAPE COD).", "36942789"),
  ("In Kenyan hospitals, adjunctive steroids lowered 30-day death, 22.6% vs 26.0%.", "41159889"),
 ]),
 ("Bronchiectasis", [
  ("CHEST 2026, for ≥2 exacerbations per year: long-term macrolide, brensocatib, or inhaled antibiotics for ≥3 months. All recommendations are conditional.", "42480819 | 42480819"),
  ("First Pseudomonas isolate: CHEST makes no recommendation for or against eradication.", "42480819"),
  ("Brensocatib lowered exacerbations to 1.02 (10 mg) and 1.04 (25 mg) per year vs 1.29 with placebo (ASPEN).", "40267423"),
  ("Hypertonic saline and carbocisteine did not significantly reduce exacerbations (CLEAR). CHEST still suggests nebulized hypertonic saline for airway clearance.", "41020514 | 42480819"),
 ]),
 ("Tuberculosis (ATS/CDC/ERS/IDSA 2025)", [
  T(["Situation", "Regimen", "Strength"], [
   ["Drug-susceptible pulmonary TB, ≥12 y", "4 months: isoniazid, rifapentine, moxifloxacin and pyrazinamide (2HPZM/2HPM)", "Conditional"],
   ["Non-severe TB, 3 months to 16 y", "4 months: 2HRZ(E)/2HR", "Strong"],
   ["Drug-resistant TB, eligible patients", "Bedaquiline, pretomanid and linezolid, with or without moxifloxacin", "See guideline"]],
   "40693952"),
  ("In ZeNix, linezolid 600 mg for 26 weeks kept 91% favorable outcomes with less toxicity than 1200 mg (neuropathy 24% vs 38%, myelosuppression 2% vs 22%).", "36053506"),
  ("A 6-month strategy for rifampicin-resistant TB was non-inferior in South Africa (86.1% vs 86.0% success). With added fluoroquinolone resistance, shortened BDLC was not non-inferior (endTB-Q).", "42341301 | 40683298"),
 ]),
 ("Non-tuberculous mycobacteria", [
  ("Test macrolide and amikacin susceptibility in M. avium complex, because results track with treatment outcome.", "32636299"),
  ("Smear-positive or cavitary disease favors starting treatment over watchful waiting.", "32636299"),
  ("M. abscessus subsp. massiliense lacks a working erm(41) gene and stays macrolide susceptible.", "32636299"),
  ("Inhaled liposomal amikacin raised culture conversion in refractory MAC disease (29.0% vs 8.9%, CONVERT). Respiratory adverse events were also more common (87.4% vs 50.0%).", "30216086 | 30216086"),
 ]),
])

chap("lm-pv", "胸內｜肺栓塞與肺高壓 Pulmonary embolism and hypertension", "", [
 ("AHA/ACC 2026 clinical categories", [
  T(["Category", "Meaning", "Setting"], [
   ["A", "Asymptomatic", "Discharge from the emergency department"],
   ["B", "Symptomatic, low clinical severity score", "Early discharge generally recommended"],
   ["C", "Raised severity score, including raised biomarkers and/or RV dysfunction", "Hospitalize"],
   ["D", "Incipient cardiopulmonary failure", "Hospitalize; advanced therapy can be considered (D1–2)"],
   ["E", "Cardiopulmonary failure with persistent hypotension", "Hospitalize; advanced therapy reasonable (E1)"]],
   "W_pe 41712677"),
  ("LMWH is preferred over unfractionated heparin, and DOACs over vitamin K antagonists.", "W_pe"),
  ("Extend anticoagulation beyond 3–6 months after a first PE without a major reversible risk factor, or with a persistent one.", "W_pe"),
  ("Ask about symptoms and function at every visit for at least 1 year to detect chronic thromboembolic disease.", "W_pe"),
 ]),
 ("Reperfusion in intermediate-risk PE", [
  T(["Trial", "Treatment vs anticoagulation", "Primary outcome", "Bleeding"], [
   ["PEITHO", "Full-dose tenecteplase", "2.6% vs 5.6%", "Extracranial 6.3% vs 1.2%; stroke 2.4% with tenecteplase"],
   ["PEITHO-3", "Reduced-dose alteplase", "4% vs 5%; not significant", "See paper"],
   ["HI-PEITHO", "Ultrasound-facilitated catheter lysis", "4.0% vs 10.3%", "Major, 4.1% within 7 days"],
   ["PRAGUE-26", "Catheter lysis", "0.7% vs 6.8%", "Clinically relevant 4.6% vs 5.0%"]],
   "24716681 43186684 41910345 42678032", "Benefit in the catheter trials came mostly from less decompensation"),
  ("Large-bore thrombectomy beat catheter lysis on a composite win ratio, but not on death or major bleeding (PEERLESS).", "39470698"),
  ("ISTH holds that hemodynamic instability is the only established indication for reperfusion.", "41354154"),
 ]),
 ("Diagnosis", [
  ("YEARS safely excluded PE and cut CTPA use by 14 percentage points; 3-month VTE was 0.61%.", "28549662"),
  ("In cancer, YEARS was as safe as CTPA alone and avoided CTPA in 22%.", "42437322"),
 ]),
 ("Pulmonary arterial hypertension", [
  ("ERS 2026: add sotatercept in treated patients at intermediate-low, intermediate-high or high risk (high-certainty evidence). No recommendation is made for low-risk patients.", "42705705 | 42705705"),
  T(["Trial", "Population", "Result (sotatercept vs placebo)"], [
   ["STELLAR", "Functional class II–III", "6-minute walk +40.8 m at 24 wk"],
   ["ZENITH", "Class III–IV, high risk of death", "Events 17.4% vs 54.7%"],
   ["HYPERION", "Diagnosed <1 year", "Events 10.6% vs 36.9%"]],
   "36877098 40167274 41025556"),
 ]),
])

chap("lm-onc", "胸內｜肺癌藥物治療 Systemic therapy for lung cancer", "Approvals and NHI coverage in Taiwan differ from the trials", [
 ("EGFR-mutated NSCLC", [
  T(["Setting", "Regimen", "Result"], [
   ["First line, FLAURA2", "Osimertinib + chemotherapy vs osimertinib", "PFS HR 0.62; 57% vs 41% progression-free at 24 mo"],
   ["First line, MARIPOSA", "Amivantamab–lazertinib vs osimertinib", "OS HR 0.75; 3-y OS 60% vs 51%; more grade ≥3 events (80%)"],
   ["First line with TP53 co-mutation", "Osimertinib + chemotherapy vs osimertinib", "PFS 34.0 vs 15.6 mo"],
   ["Stage III after chemoradiation, LAURA", "Osimertinib vs placebo", "PFS 39.1 vs 5.6 mo"],
   ["After EGFR TKI, HARMONi-A", "Ivonescimab + chemotherapy vs chemotherapy", "OS 16.8 vs 14.1 mo"]],
   "37937763 40923797 42574006 38828946 42307937"),
  ("The Taiwan 2025 guideline lists first- and second-line options for non-squamous NSCLC with actionable drivers, graded by level of evidence.", "41708470"),
 ]),
 ("NSCLC without a driver", [
  ("Pembrolizumab plus platinum–pemetrexed improved 12-month survival in non-squamous disease (69.2% vs 49.4%, KEYNOTE-189).", "29658856"),
  ("Ivonescimab beat pembrolizumab for PFS in PD-L1-positive disease (11.1 vs 5.8 months, HARMONi-2). With chemotherapy in squamous disease, OS was 27.9 vs 23.7 months against tislelizumab (HARMONi-6); both trials were done in China.", "40057343 | 42218899"),
  ("Unresectable stage III: durvalumab after chemoradiation gave PFS of 16.8 vs 5.6 months (PACIFIC).", "28885881"),
  ("ASCO keeps two living guidelines for stage IV disease, with and without driver alterations. Check the current version number.", "42956324 41632927 | 42956324"),
 ]),
 ("Small-cell lung cancer", [
  T(["Setting", "Treatment", "Median OS"], [
   ["Limited stage after chemoradiation (ADRIATIC)", "Durvalumab vs placebo", "55.9 vs 33.4 mo"],
   ["Extensive stage maintenance (IMforte)", "Lurbinectedin + atezolizumab vs atezolizumab", "HR 0.73"],
   ["Second line", "Tarlatamab vs chemotherapy", "13.6 vs 8.3 mo"]],
   "39268857 40473449 40454646"),
 ]),
])

chap("lm-rf", "胸內｜呼吸衰竭與睡眠呼吸 Respiratory failure and sleep", "", [
 ("Noninvasive support (ATS 2026)", [
  T(["Problem", "Recommendation"], [
   ["Acute hypoxemic failure", "High-flow nasal cannula: strong. NIV or CPAP: conditional, with close monitoring"],
   ["Acute hypercapnic failure", "NIV: strong. High flow only for less severe hypercapnia with mild acidemia (e.g. pH >7.25): conditional"]],
   "42371750"),
  ("High flow vs standard oxygen in 1,110 patients: 28-day death was 14.6% in both groups; intubation was 42.4% vs 48.4%.", "41841715"),
  ("High flow met non-inferiority to NIV in four of five patient groups (RENOVATE). Results in COPD, immunocompromise and cardiogenic edema remain uncertain.", "39657981 | 39657981"),
 ]),
 ("ARDS", [
  ("Tidal volume about 6 mL/kg predicted body weight lowered mortality vs 12 mL/kg (31.0% vs 39.8%).", "10793162"),
  ("Driving pressure was the ventilator variable most strongly tied to survival.", "25693014"),
  ("SCCM 2026 conditionally recommends neuromuscular blockade when PaO2/FiO2 is <150. The earlier ROSE trial found no mortality benefit from routine early infusion.", "41773929 | 31112383"),
  ("Avoid sevoflurane as routine sedation in moderate to severe ARDS: 90-day survival was 47.1% vs 55.7% with propofol. Isoflurane did not lower hospital mortality (SAVE-ICU).", "40098564 | 42872958"),
 ]),
 ("Sleep apnea", [
  ("ERS/ESRS 2026: CPAP is strongly recommended with excessive daytime sleepiness. Without it, either CPAP or no treatment is acceptable.", "42860272 | 42860272"),
  ("CPAP did not prevent cardiovascular events in minimally sleepy patients (SAVE, 17.0% in the CPAP group).", "27571048"),
  ("Tirzepatide lowered AHI by about 20 events per hour more than placebo in one trial of OSA with obesity (SURMOUNT-OSA trial 1). Orforglipron and retatrutide also lowered AHI in 2026 phase 3 trials.", "38912654 | 43002161 42904878"),
 ]),
])

chap("ls-lung", "胸外｜肺癌手術與輔助治療 Lung cancer surgery and perioperative therapy", "", [
 ("How much lung to resect", [
  T(["Trial", "Tumor", "Result"], [
   ["JCOG0802", "≤2 cm, consolidation ratio >0.5", "5-y OS 94.3% segmentectomy vs 91.1% lobectomy"],
   ["CALGB 140503", "≤2 cm, confirmed node-negative", "Sublobar non-inferior: DFS HR 1.01; OS HR 0.95"],
   ["JCOG1211 (single arm)", "Ground-glass dominant, ≤3 cm", "5-y relapse-free survival 98.0% after segmentectomy"]],
   "35461558 36780674 36893780"),
  ("STS 2026 agreed on 21 statements to define and guide sublobar resection.", "42320552"),
  ("CHEST 2025: surgery is best for stage I at average or low risk, and minimally invasive surgery is preferred. For high-risk stage I, surgery is still generally favored if safe; SABR and thermal ablation are options (AATS).", "40562304 | 39672521"),
 ]),
 ("Immunotherapy around surgery", [
  T(["Trial", "Design", "Survival"], [
   ["CheckMate 816", "Neoadjuvant nivolumab + chemotherapy", "5-y OS 65.4% vs 55.0%; pCR 24.0% vs 2.2%"],
   ["KEYNOTE-671", "Perioperative pembrolizumab", "5-y OS 64.6% vs 53.6%; EFS 49.9% vs 26.5%"],
   ["RATIONALE-315", "Perioperative tislelizumab", "3-y OS 79.3% vs 69.3%"],
   ["AEGEAN", "Perioperative durvalumab", "EFS HR 0.69; OS HR 0.89"]],
   "40454642 35403841 42628840 41344593 42664473", "Compared with chemotherapy-based control arms"),
 ]),
 ("Targeted therapy", [
  T(["Driver", "Drug", "Result"], [
   ["EGFR (ADAURA)", "Osimertinib", "Stage II–IIIA disease-free at 24 mo 90% vs 44%"],
   ["ALK (ALINA)", "Alectinib vs chemotherapy", "Stage II–IIIA disease-free at 2 y 93.8% vs 63.0%"],
   ["ALK, after chemotherapy", "Ensartinib", "Stage II–IIIB disease-free at 24 mo 86.4% vs 53.5%"],
   ["RET (LIBRETTO-432)", "Selpercatinib", "Stage II–IIIA event-free at 2 y 92% vs 61%"]],
   "32955177 38598794 42418775 42223087"),
  ("Adjuvant crizotinib did not prolong disease-free survival in resected ALK-positive disease.", "42641639"),
  ("Neoadjuvant osimertinib raised major pathological response (26% with chemotherapy, 25% alone, 2% with chemotherapy only).", "40454705"),
 ]),
 ("Mediastinal staging and N2 disease", [
  ("ERS/ESGE/ESTS 2026: endosonography before mediastinoscopy, ideally EBUS plus EUS. Do not add mediastinoscopy after a negative endosonography.", "42167778 | 42167778"),
  ("Systematic EBUS finds nodal disease missed by PET in 8.6%, about 1 in 12 patients.", "43194618"),
  ("EORTC resectability: single-station N2 is mostly resectable; multistation or bulky N2 is mostly not; invasive N2 and N3 are not.", "41895314"),
  ("AATS published 13 statements on N2 disease and a revised early-stage consensus in 2026.", "42081972 42790620"),
 ]),
])

chap("ls-pleura", "胸外｜肋膜、縱膈與胸壁 Pleura, mediastinum and chest wall", "", [
 ("Pneumothorax and pleural infection", [
  ("Moderate-to-large primary spontaneous pneumothorax, age 14–50: with conservative care, 84.6% needed no intervention. The authors note the primary result was not statistically robust to missing data.", "31995686 | 31995686"),
  ("Pleural infection: t-PA plus DNase cut surgical referral at 3 months (4% vs 16%, MIST2). Either drug alone did not improve drainage.", "21830966 | 21830966"),
  ("Saline lavage alone needed longer drainage than enzyme therapy (4 vs 3 days, SCOPE).", "41713953"),
  ("Japan has an empyema guideline that separates acute, chronic and postoperative empyema.", "39969668"),
 ]),
 ("Malignant effusion", [
  ("An indwelling catheter gave fewer hospital days than talc pleurodesis (median 10 vs 12, AMPLE).", "29164255"),
  ("Daily drainage did not improve breathlessness over symptom-guided drainage, but gave more pleurodesis by 60 days (37.2% of patients, AMPLE-2).", "30037711"),
  ("Adding a catheter to thoracoscopic talc did not shorten stay significantly, but later pleural procedures fell (3% vs 34%, TACTIC).", "41763237"),
 ]),
 ("Pleural mesothelioma", [
  ("Extended pleurectomy–decortication plus chemotherapy gave shorter survival than chemotherapy alone (19.3 vs 24.8 months, MARS 2).", "38740044"),
  T(["First-line trial", "Regimen", "Median OS"], [
   ["CheckMate 743", "Nivolumab + ipilimumab vs chemotherapy", "18.1 vs 14.1 mo"],
   ["Canada/Italy/France", "Pembrolizumab + chemotherapy vs chemotherapy", "17.3 vs 16.1 mo"],
   ["MAPS", "Bevacizumab + chemotherapy vs chemotherapy", "18.8 vs 16.1 mo"]],
   "33485464 37931632 26719230"),
  ("NCCN updated its pleural mesothelioma guideline in 2026.", "42607715"),
 ]),
 ("Thymic tumors", [
  ("TNM ninth edition for thymic tumors took effect in January 2025.", "41128665"),
  ("ESMO published a new thymic tumor guideline in 2026 (no PubMed abstract).", "43165941"),
  ("Early-stage disease: 10-year freedom from recurrence was 90.2% after complete and 92.1% after limited thymectomy, from retrospective data only.", "41938082"),
  ("Robotic surgery had fewer conversions and complications than VATS, at higher cost.", "41318539"),
 ]),
 ("Chest wall and trauma", [
  ("Rib fixation was associated with lower mortality in multiple rib fractures, but most data are not randomized (3 trials among 47 studies).", "39910551"),
  ("Hypoxemia after chest trauma: NIV needed less escalation than standard oxygen (OR 0.42) or high flow (OR 0.72).", "41989256"),
  ("Small-bore tubes had similar failure to large-bore tubes for traumatic hemothorax or pneumothorax in selected patients (RR 0.95), but the evidence is underpowered.", "41287089"),
  ("Dexmedetomidine did not improve pain in non-intubated rib fracture patients and was stopped in 47.4% for adverse events.", "40900569"),
 ]),
])

chap("ls-tx", "胸外｜肺移植、減容與圍術期 Transplant, volume reduction and perioperative care", "", [
 ("Lung transplantation", [
  ("ESOT 2026 on chronic allograft dysfunction: tacrolimus over cyclosporine, plus azithromycin for prevention. Montelukast can be considered in early BOS; antifibrotics are not supported in BOS.", "42827470 | 42827470"),
  ("Up to half of recipients develop it within 5 years.", "42827470"),
  ("PAH: bilateral lung transplant suits most patients; severe RV dysfunction may need VA-ECMO bridging.", "40276473"),
  ("Frailty assessment is part of candidate evaluation; ISHLT now gives practical advice on tools and follow-through.", "42622599"),
 ]),
 ("Lung volume reduction", [
  ("Surgery (NETT): no overall survival gain, but more patients improved exercise capacity by >10 W at 24 months (15% vs 3%).", "12759479"),
  ("Endobronchial valves help only without collateral ventilation. FVC rose by 347 mL and 6-minute walk by 74 m over control, with pneumothorax in 18% (STELVIO).", "26650153 | 26650153"),
 ]),
 ("Perioperative care", [
  ("One-lung ventilation: high PEEP did not lower pulmonary complications vs low PEEP (PROTHOR, 53.6% vs 56.4%).", "41240959"),
  ("Sugammadex gave slightly fewer pulmonary complications or deaths than neostigmine (19.0% vs 21.5%, P = 0.049).", "42263720"),
  ("ERAS elements with consensus: prehabilitation, opioid-sparing multimodal analgesia, minimally invasive surgery, early drain removal and early mobilization.", "41701146"),
 ]),
])

chap("lr-nod", "胸腔放射｜肺癌篩檢與肺結節 Screening and nodules", "", [
 ("Screening trials", [
  ("NLST enrolled 53,454 high-risk people and showed lower lung cancer mortality with low-dose CT than with radiography. NELSON: 2.50 vs 3.30 lung cancer deaths per 1,000 person-years in men at 10 years.", "21714641 | 31995683"),
  ("Taiwan TALENT, never-smokers with risk factors: lung cancer in 2.6%, mostly stage I (77.4%). Invasive cancer was more common with a family history; the authors warn of possible overdiagnosis.", "38042167 | 38042167"),
  ("Risk model selection (PLCOm2012) found cancer in 2.59% vs 2.17% with NELSON criteria (HANSE).", "41232542"),
  ("ESTI technique: effective dose <1 mSv, and volumetric software for growth.", "40848139"),
 ]),
 ("Lung-RADS v2022 (screening CT)", [
  T(["Category", "Solid nodule", "Part-solid nodule", "Management"], [
   ["2", "<6 mm; new <4 mm", "<6 mm total", "12-month LDCT"],
   ["3", "6 to <8 mm; new 4 to <6 mm", "≥6 mm total with solid part <6 mm", "6-month LDCT"],
   ["4A", "8 to <15 mm; growing <8 mm; new 6 to <8 mm", "Solid part 6 to <8 mm", "3-month LDCT; PET/CT if solid ≥8 mm"],
   ["4B", "≥15 mm; new or growing and ≥8 mm", "Solid part ≥8 mm; new or growing solid ≥4 mm", "Diagnostic CT, PET/CT or tissue sampling"]],
   "W_lungrads 38300206", "Pure ground-glass <30 mm is category 2; ≥30 mm at baseline is category 3. 4X = suspicious features added to category 3 or 4"),
  ("The 2022 version adds rules for airway nodules, atypical cysts and possible infection, plus stepped management.", "38300206"),
  ("European ESTI uses volume: <100 mm³ is negative, >500 mm³ needs work-up, and in between is judged by volume doubling time.", "40848139"),
 ]),
 ("Incidental nodules (Fleischner 2017)", [
  T(["Single solid nodule", "Low risk", "High risk"], [
   ["<6 mm", "No routine follow-up", "Optional CT at 12 months"],
   ["6–8 mm", "CT at 6–12 months, then consider at 18–24 months", "CT at 6–12 months, then at 18–24 months"],
   [">8 mm", "Consider CT at 3 months, PET/CT or biopsy", "Same"]],
   "28240562 W_fleischner", "For adults outside screening; not for known cancer or immunosuppression—check the original for exclusions"),
  ("Predictors of malignancy in the Brock (PanCan) model: older age, female sex, family history, emphysema, larger size, upper lobe, part-solid type, fewer nodules and spiculation.", "24004118"),
  ("Slow-growing subsolid nodules chosen for observation now have their own ACR criteria on imaging surveillance.", "42573542"),
 ]),
 ("Biopsy and ablation", [
  ("For 10–30 mm nodules, navigational bronchoscopy matched needle biopsy for accuracy (79.0% vs 73.6%) with far less pneumothorax (3.3% vs 28.3%, VERITAS).", "40387025"),
  ("Cryobiopsy raised diagnostic yield over conventional sampling, with more moderate bleeding and pneumothorax (2% vs <1%).", "42526470"),
  ("Cryoablation of early lung cancer: pooled 3-year survival 90% and pneumothorax 25%, from small single-arm studies.", "42306754"),
 ]),
])

chap("lr-stage", "胸腔放射｜分期與放射治療 Staging and radiotherapy", "", [
 ("Lung cancer TNM, ninth edition", [
  ("T categories are unchanged. N2 is split into N2a (single station) and N2b (multiple stations).", "38070600 | 37866624"),
  ("M1c is split into M1c1 (one organ system) and M1c2 (multiple organ systems); both stay in stage IVB.", "38447919"),
  T(["Subgroup", "Stage group"], [["T1 N1", "IIA"], ["T1 N2a", "IIB"], ["T3 N2a", "IIIA"], ["T2 N2b", "IIIB"]], "38447919", "Groups that need re-learning"),
  ("PET/CT is weak for nodes in part-solid adenocarcinoma: sensitivity was 28% and nodal disease was rare.", "42556560"),
  ("Mesothelioma, ninth edition: tumor size criteria enter the T category for the first time; N and M are unchanged.", "41165441"),
 ]),
 ("Stereotactic radiotherapy", [
  ("Inoperable peripheral stage I: SABR gave better local control than standard radiotherapy (CHISEL).", "30770291"),
  ("Operable stage IA: SABR survival was 87% at 5 years in a single-arm trial, with no significant difference from a matched VATS cohort (revised STARS).", "34529930"),
  T(["Trial", "Immunotherapy added to SBRT", "Result"], [
   ["I-SABR, phase 2", "Nivolumab", "4-y EFS 77% vs 53%"],
   ["S1914, phase 3", "Atezolizumab", "OS HR 1.04; grade ≥3 events 12% vs 3%"],
   ["KEYNOTE-867, phase 3", "Pembrolizumab", "EFS 31.2 vs 28.3 mo, HR 0.92"]],
   "37478883 42702214 42950173", "The phase 3 trials did not confirm the phase 2 benefit"),
 ]),
 ("Other radiotherapy guidance", [
  ("ESTRO 2026 has 42 statements on high-dose thoracic reirradiation in NSCLC, stressing cumulative organ dose.", "42468604"),
  ("Stage I–III small-cell: prophylactic cranial irradiation is still standard after response (ESTRO/EORTC); MRI surveillance is under study.", "41932500"),
  ("Extensive-stage small-cell: adding thoracic radiotherapy to atezolizumab maintenance raised toxicity without survival benefit in unselected patients (TREASURE, phase 2).", "42424047"),
 ]),
])

chap("lr-diff", "胸腔放射｜ILD、感染與肺血管影像 ILD, infection and pulmonary vascular imaging", "", [
 ("Interstitial lung abnormality (ATS 2025)", [
  ("ILA: bilateral, non-dependent abnormality in ≥5% of a lung zone. High-risk groups are no longer excluded.", "40387336 | 40387336"),
  ("Baseline: symptoms and lung function. Follow-up CT at 2–3 years, or at 12 months in some settings.", "40387336 | 40387336"),
  ("Do not biopsy or test MUC5B or telomere length routinely at baseline.", "40387336"),
  ("Pooled prevalence is 9.7%, and 47.1% progress on imaging. Subpleural fibrotic type is more likely to progress and is linked to mortality.", "39026064 | 32649920"),
 ]),
 ("ILD patterns", [
  ("Report the pattern and your confidence. ERS/ATS 2025 interstitial patterns are UIP, NSIP and bronchiolocentric interstitial pneumonia.", "42808894 | 42808894"),
  ("Use Fleischner glossary terms (2024) in reports.", "38411514"),
 ]),
 ("Chest infection", [
  T(["Test for pneumonia", "Sensitivity", "Specificity"], [
   ["Lung ultrasound, CAP vs CT", "90.0%", "90.8%"],
   ["Chest radiograph, CAP vs CT", "72.6%", "82.0%"],
   ["Lung ultrasound, ICU", "93%", "83%"],
   ["Chest radiograph, ICU", "65%", "81%"],
   ["AI on chest radiograph", "88%", "90%"]],
   "40934635 41140455 41278429", "Rows come from three separate meta-analyses"),
  ("Lung ultrasound is limited for ventilator-associated pneumonia; use other tests as well.", "40810585"),
  ("AI for TB on radiographs: sensitivity 86–91% but specificity 59–80% across five products.", "40529749"),
 ]),
 ("Pulmonary vascular imaging", [
  ("PE-RADS v2026 standardizes terms, clot location and right heart findings on CT and MR angiography.", "42479001"),
  ("ESC and Fleischner published a joint consensus on how to perform and report CTPA (2025).", "40459417"),
  ("Dual-energy CT for CTEPH: sensitivity 87.5%, specificity 91.2%.", "40544642"),
  ("MRI for PE: pooled sensitivity 0.89 and specificity 0.94, with possible publication bias.", "40114100"),
 ]),
 ("AI in chest imaging", [
  ("In a randomized trial of LDCT reading, AI found more Lung-RADS-positive nodules (16.9% vs 10.3%) without changing reading time. Follow-up recommendations also rose (15.3% vs 7.4%).", "41848489 | 41848489"),
 ]),
])
