# 內容來源檔（肺臟）：格式同 content_heart.py
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("l-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Imaging", [
  T(["Topic", "What is new"], [
   ["Lung-RADS v2026", "Whole-mm measurement; growth is ≥2 mm; PET/CT removed from 4A and diagnostic CT from 4B"],
   ["Interstitial lung abnormality", "ATS 2025: high-risk groups included; fibrosis ≥5% of lung volume counts as ILD"],
   ["ILD names", "ERS/ATS 2025: adds BIP; DIP is now alveolar macrophage pneumonia"],
   ["Pulmonary embolism", "PE-RADS v2026 and an ESC–Fleischner consensus on CTPA reporting"],
   ["Lung cancer TNM", "Ninth edition: N2a/N2b and M1c1/M1c2"],
   ["Mesothelioma, thymus, esophagus TNM", "Now ninth edition; for esophagus this is UICC only, AJCC still uses the eighth"],
   ["Biopsy", "Navigational bronchoscopy matches needle biopsy with less pneumothorax"],
   ["Esophageal cancer", "Neither CT, PET/CT nor EUS reliably confirms complete response; MRI is emerging"]], "40282527 W_uicc9 W_ajcc26 W_t9meso W_t9thym W_lr26 W_lr26b 40387336 40774805 41742658 42479001 40459417 37866624 38447919 40387025"),
 ]),
 ("Clinical: medicine and surgery", [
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
   ["Esophageal cancer", "Perioperative FLOT is preferred for locally advanced adenocarcinoma; neoadjuvant therapy is favored for cT2N0"],
   ["Staging", "TNM ninth edition: N2a and N2b"],
   ["Nodule biopsy", "Navigational bronchoscopy matches needle biopsy with less pneumothorax"]],
   "39842010 39986705 41785274 42974958 41806208 W_pe 43186684 41910345 42678032 42705705 42371750 40774805 40387336 41340493 40693952 35461558 36780674 40454642 42628840 37866624 40387025"),
 ]),
])

chap("lr-cxr", "胸腔放射｜胸部 X 光、管路與肺部超音波 Radiograph, lines and lung ultrasound", "", [
 ("Lines and tubes", [
  T(["Device", "Desired tip position"], [
   ["Endotracheal tube", "3–5 cm above the carina"],
   ["Enteric tube", "Side port below the gastroesophageal junction"],
   ["Pulmonary artery catheter", "Right or left main pulmonary artery, proximal to the interlobar artery"]], "33194308"),
 ]),
 ("Lobar collapse", [
  ("Direct signs of volume loss: displaced fissures and vascular crowding. Indirect signs: elevated hemidiaphragm, rib crowding, mediastinal shift toward the collapse, hilar displacement and overinflation of other lobes.", "W_core"),
  T(["Collapsed lobe", "Radiographic clue"], [
   ["Right upper", "Minor fissure displaced upward; reverse-S contour (Golden S sign) when an obstructing mass is present"],
   ["Right middle", "Subtle; right heart border silhouetted, anterior wedge on lateral view"],
   ["Right lower", "Wedge-shaped retrocardiac opacity"],
   ["Left upper", "Veil-like opacity on frontal view; crescent of air beside the aortic arch (luftsichel sign)"],
   ["Left lower", "Triangular retrocardiac opacity, hilum pulled down, flattened left heart border (flat waist sign)"]], "W_core", "Lobar collapse on chest radiograph"),
  ("Golden S sign should raise concern for malignancy. Do not mistake left upper lobe collapse for pneumonia: a mass may be the cause.", "W_core"),
  ("The luftsichel sign indicates complete left upper lobe atelectasis with a hyperinflated left lower lobe.", "38445227"),
  ("Round atelectasis: rounded opacity next to abnormal pleura, with a comet tail sign.", "W_core"),
 ]),
 ("Pneumothorax", [
  ("Key sign: visible visceral pleural line with a lucent space beyond it that has no lung markings.", "41295559"),
  ("Supine radiograph: a deep sulcus sign may be the only clue.", "41295559"),
  ("Pitfall: skin folds can mimic a pleural line.", "41295559"),
  ("Tension: mediastinal shift away from the pneumothorax and inferior displacement of the diaphragm.", "41295559"),
  ("CT is the definitive test and shows the underlying cause.", "41295559"),
  ("“Large” by either of two methods: ≥2 cm from lung edge to chest wall at the hilum, or ≥3 cm at the apex.", "38482187"),
 ]),
 ("Pulmonary edema and ARDS", [
  ("Early hydrostatic edema: wider vascular pedicle and cephalization (upper lobe veins as large as or larger than lower lobe veins).", "33163585"),
  ("Next: Kerley lines from interlobular septal edema, then alveolar filling with ground-glass opacity and consolidation.", "33163585"),
  ("ARDS versus heart failure: cardiomegaly and large pleural effusions are often absent in ARDS.", "33163585"),
  ("Asymmetric edema: prolonged decubitus position, bullous emphysema, severe mitral regurgitation, re-expansion or pulmonary vein occlusion.", "33163585"),
 ]),
 ("Lung ultrasound", [
  ("B-lines: laser-like vertical artifacts from the pleural line to the bottom of the screen, moving with lung sliding. They occur in edema, interstitial disease, contusion and pneumonia.", "35993596"),
  ("Pneumothorax: absent pleural sliding, supported by a lung point.", "35993596"),
  ("Children (2026 Delphi): lung US is a valid alternative to radiography in selected pneumonia scenarios, not a universal replacement. Consensus supported follow-up and pleural effusion assessment and drainage; predicting oxygen requirement did not reach consensus.", "43162190"),
  ("Lung sliding (seashore sign) argues against pneumothorax at that point; a lung point indicates pneumothorax.", "40429451"),
 ]),
])

chap("lr-nod", "胸腔放射｜肺癌篩檢與肺結節 Screening and nodules", "", [
 ("Lung-RADS v2026 (screening CT)", [
  T(["Category", "Solid nodule", "Management"], [
   ["1 Negative", "No nodule; benign calcification or fat; typical juxtapleural nodule <10 mm", "12-month CT"],
   ["2 Likely Benign or Indolent Behavior", "<6 mm at baseline or stable; new <4 mm; slow-growing <8 mm", "12-month CT"],
   ["3 Low Suspicion", "≥6 to <8 mm at baseline; new 4 to <6 mm", "6-month LDCT"],
   ["4A Moderate Suspicion", "≥8 to <15 mm at baseline; new 6 to <8 mm; growing <8 mm", "3-month LDCT and/or referral"],
   ["4B High Suspicion", "≥15 mm at baseline; new, slow-growing or growing ≥8 mm", "PET/CT (solid ≥8 mm), tissue sampling and/or referral"]], "W_lr26", "Released November 2026; replaces v2022"),
  T(["Category", "Part-solid nodule", "Pure ground-glass nodule"], [
   ["1 Negative", "—", "<6 mm at baseline or new"],
   ["2 Likely Benign or Indolent Behavior", "<6 mm total mean diameter at baseline or stable", "≥6 to <30 mm, any behavior; ≥30 mm if stable or slow-growing"],
   ["3 Low Suspicion", "≥6 mm total with solid <6 mm at baseline; new <6 mm total", "≥30 mm at baseline or new"],
   ["4A Moderate Suspicion", "≥6 mm total with solid ≥6 to <8 mm at baseline; new or growing solid component <4 mm", "—"],
   ["4B High Suspicion", "Solid ≥8 mm at baseline; new, slow-growing or growing solid component ≥4 mm", "≥30 mm growing"]], "W_lr26", "Management is the same as for the solid nodule category"),
  T(["Lung-RADS v2026", "Airway nodule", "Atypical pulmonary cyst"], [
   ["2", "Subsegmental at baseline, new or stable", ""],
   ["3", "", "Multilocular without solid component at baseline; growing cystic component of a thick-walled cyst; cyst that becomes multilocular"],
   ["4A", "Segmental or more proximal at baseline or new", "Thick-walled cyst; growing multilocular cyst, or with new or growing ground-glass component"],
   ["4B", "Segmental or more proximal persisting at 3 months; growing subsegmental", "Thick-walled cyst with growing wall thickness or nodularity; multilocular cyst with a solid component"]], "W_lr26", "Thin-walled (<2 mm) unilocular cysts are benign and not classified; air within a proximal airway abnormality often favors secretions (not classified)"),
  ("4X: category 3 or 4 nodule with extra suspicious features (spiculation, lymphadenopathy, overt metastasis, GGN doubling within 1 year); managed as 4B. X is a category, not a modifier; S is the modifier, for significant findings unrelated to lung cancer.", "W_lr26"),
  ("Category 0: segmental or lobar consolidation, or solid nodule ≥8 mm with high suspicion of infection/inflammation — 1–3 month LDCT. Not for ground-glass or part-solid nodules, nor on consecutive exams. Also for awaited priors or incompletely evaluated lungs.", "W_lr26"),
  ("Measurement: long and short axes and mean diameter in whole mm, in any plane that best reflects true size. Growth: ≥2 mm increase in mean diameter (for atypical cysts: diameter, wall thickness or cystic component) within 12 months.", "W_lr26 W_lr26b | W_lr26 W_lr26b"),
  ("An enlarging nodule that crosses a size threshold is reclassified by size even if it does not meet the growth definition.", "W_lr26"),
  ("Juxtapleural nodule, category 1, needs all: contact with visceral pleura, <10 mm, solid, smooth, oval/lentiform/triangular, no pleural tenting or tethering.", "W_lr26"),
  ("Stepped management: category 3 or 4A findings stable or smaller at follow-up go down one category (4A airway nodules excepted). 4B goes to 4A only if stable at 3-month LDCT in patients not pursuing diagnostic evaluation.", "W_lr26"),
  ("Multidisciplinary discussion: slow-growing solid or part-solid nodules in the 4B size range, PET/CT-negative 4B findings, and uncertain next step.", "W_lr26"),
  T(["Lung-RADS change", "v2022", "v2026"], [
   ["Growth threshold", "1.5 mm", "≥2 mm within 12 months"],
   ["4A management", "Included PET/CT and tissue sampling", "3-month LDCT; clinical referral"],
   ["4B management", "Included diagnostic chest CT", "PET/CT if solid component ≥8 mm; tissue sampling; clinical referral"],
   ["Qualifying juxtapleural nodule", "Category 2", "Category 1"],
   ["Pure GGN <6 mm", "Category 2", "Category 1"],
   ["Growing pure GGN ≥30 mm", "Not addressed", "4B"],
   ["Growing subsegmental airway nodule", "Category 2", "4B"],
   ["Multilocular cyst without solid component", "4A at baseline; 4B if growing", "3 at baseline; 4A if growing"]], "W_lr26b"),
  ("Descriptors are now probability-based: 0 Inconclusive (was Incomplete), 3 Low Suspicion (was Probably Benign), 4A Moderate, 4B High, 4X Very High. Volumetric equivalents were removed from the table.", "W_lr26b"),
  ("Why PET/CT left 4A: FDG sensitivity is size dependent and insufficient in that range. A negative PET/CT in 4B is not reassuring: lepidic-predominant and mucinous adenocarcinoma and carcinoid can be false negative.", "W_lr26b"),
  ("Suspected chronic nodular disease (sarcoidosis, Langerhans cell histiocytosis, NTM): after one category 0, classify later new nodules as category 2 with clinical referral.", "W_lr26b"),
 ]),
 ("Screening trials", [
  ("NLST enrolled 53,454 high-risk people and showed lower lung cancer mortality with low-dose CT than with radiography. NELSON: 2.50 vs 3.30 lung cancer deaths per 1,000 person-years in men at 10 years.", "21714641 | 31995683"),
  ("Taiwan TALENT, never-smokers with risk factors: lung cancer in 2.6%, mostly stage I (77.4%). Invasive cancer was more common with a family history; the authors warn of possible overdiagnosis.", "38042167 | 38042167"),
  ("Risk model selection (PLCOm2012) found cancer in 2.59% vs 2.17% with NELSON criteria (HANSE).", "41232542"),
  ("ESTI technique: effective dose <1 mSv, and volumetric software for growth.", "40848139"),
  ("European ESTI uses volume: <100 mm³ is negative, >500 mm³ needs work-up, and in between is judged by volume doubling time.", "40848139"),
 ]),
 ("Incidental nodules", [
  T(["Fleischner 2017, single nodule", "<6 mm", "6–8 mm", ">8 mm"], [
   ["Solid, low risk", "No routine follow-up", "CT at 6–12 months, then consider 18–24 months", "Consider CT at 3 months, PET/CT or biopsy"],
   ["Solid, high risk", "Optional CT at 12 months", "CT at 6–12 months, then 18–24 months", "Consider CT at 3 months, PET/CT or biopsy"],
   ["Pure ground glass", "No routine follow-up", "≥6 mm: CT at 6–12 months to confirm persistence, then every 2 years until 5 years", ""],
   ["Part-solid", "No routine follow-up", "≥6 mm: CT at 3–6 months to confirm persistence; if solid part <6 mm and stable, yearly for 5 years", ""]], "28240562 W_fl1 W_fl2", "Incidental nodules in adults"),
  ("Predictors of malignancy in the Brock (PanCan) model: older age, female sex, family history, emphysema, larger size, upper lobe, part-solid type, fewer nodules and spiculation.", "24004118"),
  ("Slow-growing subsolid nodules chosen for observation now have their own ACR criteria on imaging surveillance.", "42573542"),
  ("Pulmonary nodules (ACR AC 2025): tissue sampling for enlarging or suspicious nodules, selective PET/CT, and balance yield against pneumothorax and hemorrhage.", "41721805"),
 ]),
 ("Benign or malignant?", [
  ("Benign calcification: diffuse, central or laminated suggests prior infection; popcorn suggests hamartoma.", "33178935"),
  ("Nodules <100 mm³ or <5 mm carry a cancer risk similar to having no nodule (NELSON).", "33178935"),
  ("Typical perifissural nodules are mostly intrapulmonary lymph nodes; be careful if >10 mm or atypical.", "33178935"),
 ]),
 ("Subsolid nodules and cystic cancers", [
  ("Subsolid nodules: 22% grew in pooled follow-up, and 26% of pure ground-glass nodules. After ≥2 years of stability only 5% grew; larger initial size was the most frequent risk factor.", "36136107"),
  ("Cancer with cystic airspaces is 1–4% of lung cancers and mostly adenocarcinoma. In one screening trial it made up about 22.7% of missed cancers.", "42272648"),
  ("Suspicious cyst signs: uneven wall (91.2%), a nodular component (64.0%) and a thick wall (37.4%). Watch for a wall that thickens or a new mural nodule, even if the cyst shrinks.", "42272648"),
 ]),
 ("AI", [
  ("In a randomized trial of LDCT reading, AI found more Lung-RADS-positive nodules (16.9% vs 10.3%) without changing reading time. Follow-up recommendations also rose (15.3% vs 7.4%).", "41848489 | 41848489"),
 ]),
])

chap("lr-stage", "胸腔放射｜肺癌分期與療效評估 Staging and treatment response", "", [
 ("Lung cancer TNM, ninth edition", [
  T(["T by size (unchanged from 8th)", "Diameter"], [
   ["T1a / T1b / T1c", "≤1 / >1–2 / >2–3 cm"],
   ["T2a / T2b", ">3–4 / >4–5 cm"],
   ["T3", ">5–7 cm"],
   ["T4", ">7 cm"]], "38070600", "Part-solid lesion: use only the solid or invasive part"),
  ("T categories are unchanged. N2 is split into N2a (single station) and N2b (multiple stations).", "38070600 | 37866624"),
  ("M1c is split into M1c1 (one organ system) and M1c2 (multiple organ systems); both stay in stage IVB.", "38447919"),
  T(["M0", "N0", "N1", "N2a", "N2b", "N3"], [
   ["T1", "IA", "IIA", "IIB", "IIIA", "IIIB"],
   ["T2a", "IB", "IIB", "IIIA", "IIIB", "IIIB"],
   ["T2b", "IIA", "IIB", "IIIA", "IIIB", "IIIB"],
   ["T3", "IIB", "IIIA", "IIIA", "IIIB", "IIIC"],
   ["T4", "IIIA", "IIIA", "IIIB", "IIIB", "IIIC"]], "W_t9lung 38447919", "Stage groups. T1N0: IA1, IA2, IA3 for T1a, T1b, T1c. M1a–b: IVA. M1c: IVB"),
  T(["Category", "Invasion or nodules"], [
   ["T3", "Chest wall, parietal pleura, pericardium, phrenic nerve, azygos vein, T1–T2 roots or stellate ganglion; nodule in the same lobe"],
   ["T4", "Mediastinum, trachea, carina, esophagus, diaphragm, heart, great vessels, recurrent laryngeal nerve, spine or brachial plexus; nodule in another ipsilateral lobe"]], "W_t9lung"),
  ("PET/CT is weak for nodes in part-solid adenocarcinoma: sensitivity was 28% and nodal disease was rare.", "42556560"),
 ]),
 ("Pleural mesothelioma TNM, ninth edition", [
  ("Tumor size enters the T category for the first time; N and M are unchanged.", "41165441"),
  T(["Clinical T", "Psum", "Other features"], [
   ["T1", "≤12 mm", "No fissure involvement (Fmax ≤5 mm)"],
   ["T2", ">12–30 mm, or ≤12 mm with a feature", "Fmax >5 mm, mediastinal fat invasion or one chest wall focus"],
   ["T3", ">30 mm", "With or without the T2 features"],
   ["T4", "Any", "Rib, diffuse chest wall, mediastinal organs, or through the diaphragm or pericardium"]], "40956163 W_t9meso"),
  ("Psum adds the thickest pleura in the upper, middle and lower thirds, measured perpendicular to the chest wall on axial images. The dividing levels are the top of the aortic arch and the first left atrial image.", "40956163 | 40956163"),
  ("Fmax is the thickest fissural tumor on sagittal reformats. Effusion does not count toward T.", "40956163 | 40956163"),
  T(["Stage", "TNM"], [
   ["I", "T1 N0"], ["II", "T1 N1 or T2 N0"], ["IIIA", "T1 N2, T2 N1–2 or T3 any N"], ["IIIB", "T4 any N"], ["IV", "M1"]], "W_t9meso", "N1: ipsilateral intrathoracic nodes. N2: contralateral or supraclavicular nodes"),
 ]),
 ("Response to immunotherapy", [
  ("iRECIST: a first increase is “unconfirmed” progression. Repeat imaging in 4–8 weeks to confirm it.", "36387133"),
  ("Pseudoprogression is uncommon: 1.3–9.1% with checkpoint inhibitors. A growing tumor is more likely to be true progression.", "36387133"),
 ]),
 ("CT after SBRT", [
  T(["Pattern", "Median time of onset"], [
   ["Patchy ground glass or peribronchial consolidation", "4 months"],
   ["Diffuse consolidation", "5 months"],
   ["Diffuse ground glass", "6 months"],
   ["Orbit sign or mass-like opacity", "8 months"]], "36114585", "One series of 183 tumors"),
  ("Radiation change is hard to tell from recurrence, so compare serial scans. In about half of these tumors, the treated area kept enlarging from 9 to 13 months.", "36114585"),
 ]),
 ("Drug-related lung disease", [
  ("Organizing pneumonia is the most common pattern and NSIP the second. Immune checkpoint inhibitors and targeted agents have widened the spectrum.", "36960496"),
  ("Diffuse alveolar damage: rare, acute; ground glass or dependent consolidation in most of the lung, often with crazy paving.", "36960496"),
  ("Eosinophilic pneumonia: peripheral band-like opacities with upper lobe predominance.", "36960496"),
  ("Radiation recall: acute inflammation confined to a previously irradiated field after a new drug.", "36960496"),
  ("Amiodarone: high-attenuation consolidation is a clue.", "36960496"),
  ("Use the baseline CT to look at the lung as well as the tumor. Pre-existing ILA doubled the risk of grade ≥2 pneumonitis with checkpoint inhibitors (OR 2.2).", "39090512"),
  ("Grade 1 pneumonitis has imaging findings only, so the radiologist may be the first to see it. Tell the oncologist promptly, and repeat CT within 1–2 weeks for grade ≤2 or within days for grade ≥3.", "39090512"),
 ]),
 ("Stereotactic radiotherapy", [
  ("Inoperable peripheral stage I: SABR gave better local control than standard radiotherapy (CHISEL).", "30770291"),
  ("Operable stage IA: SABR survival was 87% at 5 years in a single-arm trial, with no significant difference from a matched VATS cohort (revised STARS).", "34529930"),
  T(["Trial", "Immunotherapy added to SBRT", "Result"], [
   ["I-SABR, phase 2", "Nivolumab", "4-y EFS 77% vs 53%"],
   ["S1914, phase 3", "Atezolizumab", "OS HR 1.04; grade ≥3 events 12% vs 3%"],
   ["KEYNOTE-867, phase 3", "Pembrolizumab", "EFS 31.2 vs 28.3 mo, HR 0.92"]], "37478883 42702214 42950173", "The phase 3 trials did not confirm the phase 2 benefit"),
 ]),
 ("Other radiotherapy guidance", [
  ("ESTRO 2026 has 42 statements on high-dose thoracic reirradiation in NSCLC, stressing cumulative organ dose.", "42468604"),
  ("Stage I–III small-cell: prophylactic cranial irradiation is still standard after response (ESTRO/EORTC); MRI surveillance is under study.", "41932500"),
  ("Extensive-stage small-cell: adding thoracic radiotherapy to atezolizumab maintenance raised toxicity without survival benefit in unselected patients (TREASURE, phase 2).", "42424047"),
 ]),
])

chap("lr-diff", "胸腔放射｜間質性與瀰漫性肺病 Interstitial and diffuse lung disease", "", [
 ("Interstitial lung abnormality (ATS 2025)", [
  ("ILA: bilateral, non-dependent abnormality in ≥5% of a lung zone. High-risk groups are no longer excluded.", "40387336 | 40387336"),
  ("Baseline: symptoms and lung function. Follow-up CT at 2–3 years, or at 12 months in some settings.", "40387336 | 40387336"),
  ("Do not biopsy or test MUC5B or telomere length routinely at baseline.", "40387336"),
  ("Pooled prevalence is 9.7%, and 47.1% progress on imaging. Subpleural fibrotic type is more likely to progress and is linked to mortality.", "39026064 | 32649920"),
  ("ILD rather than ILA, any of: attributable symptoms; abnormal or declining lung function; fibrosis ≥5% of total lung volume; progression on imaging.", "40387336"),
  ("CT screening for ILA/ILD: adults with high-risk connective tissue disease; age ≥50 with a first-degree relative with familial pulmonary fibrosis. Document presence or absence of ILA on lung cancer screening CT.", "40387336"),
 ]),
 ("CT patterns (ERS/ATS 2025)", [
  T(["Pattern", "CT clues"], [
   ["NSIP", "Symmetric ground glass and fine reticulation, lower lobe; subpleural sparing; honeycombing rare"],
   ["Bronchiolocentric (BIP)", "Airway-centered fibrosis or reticulation, centrilobular nodules, tree-in-bud; may trap air"],
   ["Diffuse alveolar damage", "Diffuse ground glass with patchy, often dependent, consolidation"],
   ["Organizing pneumonia", "Peripheral or peribronchovascular consolidation, perilobular opacities, reversed halo"],
   ["Alveolar macrophage pneumonia (was DIP)", "Diffuse basal ground glass, mild reticulation, occasional small cysts"],
   ["Chronic eosinophilic pneumonia", "Peripheral, upper lobe consolidation and ground glass"],
   ["Alveolar proteinosis", "Crazy paving, bilateral and symmetric"],
   ["Lipoid pneumonia", "Fat density within consolidation"]], "41742658", "UIP is listed separately below"),
  ("Report the pattern and your confidence. ERS/ATS 2025 interstitial patterns are UIP, NSIP and bronchiolocentric interstitial pneumonia.", "42808894 | 42808894"),
  ("Use Fleischner glossary terms (2024) in reports.", "38411514"),
 ]),
 ("UIP and fibrosis", [
  ("UIP: subpleural and basal predominant, often heterogeneous. Distinguish honeycombing from paraseptal emphysema.", "35486072"),
  ("The 2022 guideline keeps four HRCT patterns: UIP, probable UIP, indeterminate for UIP, alternative diagnosis.", "35486072"),
  ("Traction bronchiectasis is a key marker of fibrosis severity and prognosis.", "33543848"),
 ]),
 ("Progressive pulmonary fibrosis", [
  ("Needs fibrosis on CT in an ILD other than IPF, plus two of three within 1 year: worse symptoms, worse lung function, or progression on CT.", "40799208"),
  ("CT progression means any of: more traction bronchiectasis, new ground glass with traction bronchiectasis, new or coarser reticulation, new or more honeycombing, or more volume loss.", "40799208"),
  ("Compare matched levels on both scans. Describe progression in the report, but make the diagnosis in a multidisciplinary meeting.", "40799208"),
 ]),
 ("Hypersensitivity pneumonitis", [
  ("Hypersensitivity pneumonitis: ill-defined centrilobular nodules (<5 mm), mosaic attenuation, expiratory air trapping.", "32706311"),
  ("“Three-density pattern” replaces “headcheese sign”: three attenuations on inspiratory CT.", "32706311"),
  ("Expiratory CT raises diagnostic confidence in suspected HP.", "32706311"),
 ]),
 ("Occupational lung disease", [
  ("Asbestosis: early subpleural dots and curvilinear lines; pleural plaques may accompany advanced disease.", "33689008"),
  ("Silicosis: conglomerate masses usually lie in the upper lung zones.", "33689008"),
 ]),
 ("Sarcoidosis", [
  ("Sarcoidosis: bilateral hilar lymphadenopathy with perilymphatic micronodules, upper lobe predominant. Galaxy sign: small nodules around a large one.", "19885319"),
  ("Nodal calcification in 25–50% of sarcoidosis, sometimes eggshell; reflects longer disease.", "19885319"),
  ("FDG PET/CT for pulmonary sarcoidosis: pooled sensitivity 0.971 and specificity 0.873. Uptake fell after treatment in all included studies.", "39044038"),
 ]),
 ("Cystic lung disease", [
  T(["Disease", "Clues"], [
   ["LAM", "Women of childbearing age; tuberous sclerosis, pneumothorax, chylothorax"],
   ["PLCH", "Young smokers; upper and mid lung nodules and bizarre cysts, sparing bases and costophrenic angles"],
   ["Birt-Hogg-Dubé", "Basal, peripheral and paramediastinal; fewer, larger cysts; fibrofolliculomas, renal tumors"],
   ["LIP", "Sjögren, HIV; cysts mostly <3 cm; cysts may remain after GGO clears"]], "31464115"),
 ]),
 ("Pulmonary alveolar proteinosis", [
  ("CT: ground-glass opacity in all patients of one series, with interlobular or intralobular septal thickening in 88%.", "30505485"),
 ]),
])

chap("lr-inf", "胸腔放射｜肺部感染影像 Imaging of lung infection", "", [
 ("Which test?", [
  T(["Test for pneumonia", "Sensitivity", "Specificity"], [
   ["Lung ultrasound, CAP vs CT", "90.0%", "90.8%"],
   ["Chest radiograph, CAP vs CT", "72.6%", "82.0%"],
   ["Lung ultrasound, ICU", "93%", "83%"],
   ["Chest radiograph, ICU", "65%", "81%"],
   ["AI on chest radiograph", "88%", "90%"]], "40934635 41140455 41278429", "Rows come from three separate meta-analyses"),
  ("Lung ultrasound is limited for ventilator-associated pneumonia; use other tests as well.", "40810585"),
 ]),
 ("Bacterial pneumonia clues", [
  T(["Organism", "Imaging clue"], [
   ["Streptococcus pneumoniae", "Lobar consolidation; cavitation rare"],
   ["Staphylococcus aureus", "Bronchopneumonia, abscess; pneumatoceles, which can rupture"],
   ["Klebsiella", "Lobar consolidation with a bulging fissure"],
   ["Legionella", "Rapid spread, bilateral in half; imaging lags behind recovery"],
   ["Mycoplasma", "Centrilobular nodules, lobular consolidation, bronchial wall thickening"],
   ["Anaerobes (aspiration)", "Dependent segments, right more than left; cavity or abscess"]], "31481992"),
 ]),
 ("Tuberculosis", [
  ("Post-primary TB: apical and posterior upper lobes, then superior segment of lower lobes; cavities in about half, often multiple with thick irregular walls.", "35001143"),
  ("Tree-in-bud and centrilobular nodules = endobronchial spread; miliary nodules = hematogenous spread.", "35001143"),
  ("Primary TB: most common in infants and young children; lymphadenopathy, lower lobe disease and pleural effusion.", "35001143"),
  ("“Active TB” is now preferred to primary and post-primary as the reporting term.", "39363908"),
  ("TB nodes: often >2 cm with a low-density center and rim enhancement.", "39363908"),
  ("Tuberculoma can mimic a tumor; small satellite nodules are seen in up to 80%.", "39363908"),
  ("Hemoptysis in old TB: look for aspergilloma, bronchiectasis and Rasmussen aneurysm, a pulmonary artery aneurysm beside a cavity. Arterial-phase CT shows it, and embolization can treat it.", "39363908"),
  ("AI for TB on radiographs: sensitivity 86–91% but specificity 59–80% across five products.", "40529749"),
 ]),
 ("Non-tuberculous mycobacteria", [
  ("Compared with TB, NTM showed more thin-walled cavities, bronchiectasis and centrilobular nodules, especially in the middle lobe and lingula. Thick-walled cavities, consolidation, calcification and effusion were less common.", "36118540"),
 ]),
 ("Immunocompromised patient", [
  T(["Pattern", "Consider"], [
   ["Predominant ground-glass opacity", "Pneumocystis jirovecii or viral infection"],
   ["Ground glass, parahilar, with cysts", "Pneumocystis rather than CMV"],
   ["More nodular, basal predilection", "CMV"],
   ["Macronodule >1 cm with CT halo sign", "Angioinvasive aspergillosis or candidiasis"],
   ["Air crescent sign", "Recovery phase of angioinvasive aspergillosis"],
   ["Miliary or interstitial", "Tuberculosis, CMV, VZV, Pneumocystis, cryptococcosis"]], "35722641", "CT pattern and likely organism"),
  ("Halo and reversed halo signs are not specific: also seen in other fungi, tuberculosis, hemorrhagic metastases, Kaposi sarcoma, vasculitis and organizing pneumonia.", "35722641"),
  ("Always consider mixed infection, such as tuberculosis and aspergillosis in one cavity.", "35722641"),
  ("Pneumocystis: ground glass is the most common finding, but peripheral and upper lobe variants are frequent. Nodules, masses or cavities should raise suspicion of coinfection.", "41954473"),
  ("HIV: combine the CT pattern with the CD4 count. After antiretroviral therapy starts, immune reconstitution can unmask or worsen infection.", "42126966"),
 ]),
 ("Aspergillosis", [
  ("Chronic pulmonary aspergillosis occurs in structurally abnormal lungs; forms range from simple aspergilloma to chronic cavitary, subacute invasive and fibrotic disease.", "36375457"),
 ]),
])

chap("lr-air", "胸腔放射｜氣道與肺氣腫 Airways and emphysema", "", [
 ("Bronchiectasis and emphysema", [
  ("Emphysema types: centrilobular, panlobular and paraseptal (next to the pleura). Usual CT density cut-off: −950 HU.", "33313212"),
  ("Bronchiectasis: bronchoarterial ratio >1; lack of tapering >2 cm beyond a bifurcation is the most sensitive sign.", "31508157"),
  ("German bronchiectasis guideline (2026), CT criteria, at least one of: bronchoarterial ratio ≥1, no tapering toward the periphery, airways visible within 1 cm of the visceral pleura. A ratio ≥1.5 (inner bronchial diameter) gives the highest confidence, but the ratio is not an absolute cut-off.", "43194622"),
  ("Bronchiectasis CT technique: slices ≤1 mm, typically without IV contrast; contrast may be warranted for suspected vascular complications such as hemoptysis. MRI can be considered in younger patients.", "43194622"),
  ("Upper-lobe bronchiectasis: cystic fibrosis, sarcoidosis, post-tuberculous or radiation fibrosis. Central bronchiectasis with high-attenuation mucus suggests ABPA.", "31508157"),
 ]),
 ("CT before endobronchial valves", [
  T(["Fissure completeness on CT", "What it means"], [
   [">95%", "CT alone predicts response as well as a Chartis test"],
   ["75–90%", "CT alone is not enough; add Chartis"],
   ["<75%", "Valves will not work"]], "29049667", "Chartis measures collateral ventilation at bronchoscopy"),
 ]),
 ("Trachea and central airways", [
  ("Most common primary tracheal tumor is squamous cell carcinoma (men, smokers); adenoid cystic carcinoma is second, affects both sexes equally and younger patients.", "31076268"),
  ("Diffuse smooth wall thickening that spares the posterior wall suggests relapsing polychondritis.", "31076268"),
  ("About 25% of carcinoid tumors contain calcification.", "31076268"),
 ]),
 ("Congenital lung disease", [
  ("Sequestration is identified by its systemic arterial supply. The extralobar type has its own pleura and drains to systemic veins.", "34716817"),
 ]),
])

chap("lr-pv", "胸腔放射｜肺血管影像 Pulmonary vascular imaging", "", [
 ("Acute pulmonary embolism", [
  ("RV/LV diameter ratio >1 is the only CTPA finding validated for prognosis in pulmonary embolism: about 2.5-fold all-cause and 5-fold PE-related mortality risk.", "39728220"),
  ("Always state whether the right heart is strained: RV/LV >1, septal flattening or bowing, and a dilated pulmonary artery. In a UK audit, about one third of reports did not comment on the right ventricle.", "40656514"),
  ("PE-RADS v2026 standardizes terms, clot location and right heart findings on CT and MR angiography.", "42479001"),
  ("ESC and Fleischner published a joint consensus on how to perform and report CTPA (2025).", "40459417"),
  ("MRI for PE: pooled sensitivity 0.89 and specificity 0.94, with possible publication bias.", "40114100"),
  ("V/Q scan positive for pulmonary embolism: mismatch of at least one segment or two subsegments in a vascular pattern.", "31410539"),
  ("Acute PE management (ACR AC 2025): stratify as high, intermediate or low risk. High-risk options: anticoagulation, systemic thrombolysis, catheter-directed therapy, surgical embolectomy; low risk typically anticoagulation alone.", "41193046"),
  ("Known clot, suspected recurrent or residual PE: V/Q scan and CTA are the usual initial tests; in chronic thromboembolic disease CTA is often used first to map disease burden.", "40409881"),
 ]),
 ("Chronic thromboembolic disease", [
  ("Chronic thromboembolic disease: webs and bands, laminated defects at obtuse angles, bronchial collaterals, mosaic attenuation.", "26029645"),
  ("Dual-energy CT for CTEPH: sensitivity 87.5%, specificity 91.2%.", "40544642"),
 ]),
 ("Pulmonary hypertension", [
  ("Main pulmonary artery >29 mm suggests pulmonary hypertension; >32 mm is more specific. A normal size does not exclude mild disease.", "26029645"),
  ("Smooth septal thickening with pleural effusions favors pulmonary veno-occlusive disease.", "26029645"),
 ]),
 ("Pulmonary arteriovenous malformation", [
  ("CT shows a round or lobulated peripheral nodule with a feeding artery and a slightly larger draining vein. About 80% are simple, with one feeder.", "35029077"),
  ("Embolize when a feeding artery as small as 2 mm is technically reachable, when the lesion grows, or with paradoxical emboli or symptomatic hypoxemia.", "35029077"),
  ("Success on follow-up CT: the draining vein disappears or shrinks by ≥70%. Up to 20% reperfuse or a new lesion appears.", "35029077"),
 ]),
])

chap("lr-med", "胸腔放射｜縱膈與胸腺 Mediastinum and thymus", "", [
 ("Compartments and common masses", [
  ("ITMIG compartments: prevascular, visceral, paravertebral. The visceral–paravertebral boundary joins points 1 cm behind the anterior vertebral margin.", "32783412 28129068 | 32783412"),
  ("Thymic hyperplasia contains fat and loses signal on out-of-phase images, unlike thymic tumors.", "32783412"),
  ("Bronchogenic cyst: most often near the carina. Mature teratoma: fat, calcification, fluid and soft tissue.", "32783412"),
 ]),
 ("Mediastinal cysts", [
  ("Foregut cysts: smooth, round, non-enhancing lesions of 0–20 HU. Bronchogenic cysts lie near the carina; neurenteric cysts are paravertebral with vertebral anomalies.", "42763611"),
  ("CT often misdiagnoses thymic cysts, especially when <3 cm or >20 HU. MRI helps: very bright T2 signal is specific for a cyst but not sensitive.", "36582977"),
  ("Do not biopsy a suspected thymic cyst before surgery: samples are often unhelpful and infection is a risk.", "36582977"),
 ]),
 ("Thymic epithelial tumors", [
  ("Low-risk thymoma: well-circumscribed, smooth, round, with a capsule and internal septa. High-risk (B2/B3): irregular shape and heterogeneous enhancement.", "39161582"),
  ("Thymic carcinoma: more heterogeneous, more local infiltration and more distant metastasis.", "39161582"),
  ("Thymoma often spreads to the pleura; nodal and distant metastases are infrequent.", "39161582"),
  ("Chemical shift MRI helps confirm thymic hyperplasia by showing fat when CT is inconclusive.", "39161582"),
 ]),
 ("Thymic tumor TNM, ninth edition", [
  T(["T", "Invasion"], [
   ["T1a", "≤5 cm; thymus or mediastinal pleura"],
   ["T1b", ">5 cm; same structures"],
   ["T2", "Pericardium, lung or phrenic nerve"],
   ["T3", "Brachiocephalic vein, superior vena cava, chest wall, extrapericardial pulmonary vessels"],
   ["T4", "Aorta, arch vessels, intrapericardial pulmonary vessels, myocardium, trachea or esophagus"]], "W_t9thym 41128665", "Effective January 2025 (AJCC)"),
  ("Main changes: size (5 cm) now matters within T1, and lung or phrenic nerve invasion moved from T3 to T2.", "38276116"),
  ("N1: anterior (perithymic) nodes. N2: deep cervical or thoracic nodes.", "38276116"),
  T(["Stage", "TNM"], [
   ["I", "T1 N0"], ["II", "T2 N0"], ["IIIA / IIIB", "T3 N0 / T4 N0"], ["IVA", "N1, or M1a (pleural or pericardial nodules)"], ["IVB", "N2, or M1b (lung nodules or distant)"]], "W_t9thym"),
 ]),
])

chap("lr-eso", "胸腔放射｜食道癌影像 Esophageal cancer imaging", "", [
 ("TNM, UICC ninth edition", [
  T(["Category", "Definition"], [
   ["T1a", "Lamina propria or muscularis mucosae"],
   ["T1b", "Submucosa"],
   ["T2", "Muscularis propria"],
   ["T3", "Adventitia, including fat around the esophagus"],
   ["T4a", "Pleura, pericardium, azygos vein, diaphragm or peritoneum"],
   ["T4b", "Other structures such as aorta, vertebral body or trachea"],
   ["N1 / N2 / N3", "1–2 / 3–6 / ≥7 regional nodes"]], "W_t9eso"),
  ("Regional nodes include celiac and neck paraesophageal nodes, but not supraclavicular nodes.", "W_t9rcp"),
  T(["Clinical stage", "Squamous cell carcinoma", "Adenocarcinoma"], [
   ["I", "T1 N0–1", "T1 N0"],
   ["II", "T2 N0–1; T3 N0", "IIA: T1 N1; IIB: T2 N0"],
   ["III", "T1–2 N2; T3 N1–2", "T2 N1; T3–T4a N0–1"],
   ["IVA", "T4 N0–2; any N3", "T1–T4a N2; T4b N0–2; any N3"],
   ["IVB", "M1", "M1"]], "W_t9eso"),
  ("UICC recommends its ninth edition from January 2026. The 2026 AJCC list still keeps the eighth edition for esophagus, so state which system you report.", "W_uicc9 | W_ajcc26"),
  ("T4a organs are resectable; T4b organs are unresectable.", "40282527"),
  ("Junction tumors (eighth-edition rule; ninth-edition wording not verified): Siewert 1 and 2 are staged as esophageal cancer, Siewert 3 (epicenter 2–5 cm into the stomach) as gastric cancer.", "35671095"),
  ("Lymphatic drainage runs both ways along the esophagus, so nodes and satellite nodules can appear anywhere along its length.", "35671095"),
 ]),
 ("Which test for which question", [
  T(["Test", "Strength", "Limit"], [
   ["EUS", "T1a vs T1b; nodes 80% sensitive, 70% specific; allows FNA", "Impassable stricture in 20–30%"],
   ["CT", "Aortic and airway invasion, distant spread", "Cannot show wall layers; nodes 50% sensitive, 83% specific (1 cm short axis)"],
   ["FDG PET/CT", "Distant metastases: 71% sensitive vs 52% for CT", "Nodes beside the tumor: 57% sensitive, 85% specific"],
   ["MRI", "T2 or less vs T3 or more: 86% sensitive, 86% specific", "Nodes 71% sensitive, 72% specific"]], "35671095 33145093 33787334"),
  ("CT signs: fat infiltration around the esophagus suggests T3; loss of the fat plane with a mediastinal structure suggests T4.", "33145093"),
  ("Pitfall: fat planes are also lost after surgery or radiotherapy and in cachexia.", "33145093"),
  ("CT is close to 100% sensitive for aortic or airway invasion, but specificity is only 52–97%.", "33145093"),
  ("Add bronchoscopy for upper thoracic tumors. For distal adenocarcinoma that is cT3–4 or node-positive, add laparoscopy with peritoneal cytology (SEOM 2025).", "41784706 | 41784706"),
  ("cT2N0 is often wrong: upstaging after resection ranged from 21.4% to 63.4% across studies.", "41785274"),
 ]),
 ("Recent studies", [
  ("Routine chest CT can show esophageal cancer but misses many: suspicion on CT was 92.9% specific and 63.5% sensitive (85 cancers, 85 controls). Hiatal hernia was often present in missed cases.", "42838881 | 42838881"),
  ("After preoperative therapy, MRI beat CT for tracheal invasion (AUC 0.943–0.990 vs 0.529–0.706), with better reader agreement. Only 26 patients: use MRI when CT is equivocal.", "41137917 | 41137917"),
  ("STIRMCO, 60 patients: MRI plus PET/CT separated curative from palliative disease with an AUC of 0.92, not significantly different from CT, EUS and PET/CT (0.78).", "40379940"),
 ]),
 ("MRI technique", [
  ("T2-weighted imaging separates the wall layers and shows fat invasion (T3). Do not use fat saturation routinely, because it hides fat infiltration.", "40282527 | 40282527"),
  ("Diffusion b-values used in studies: 600–1000.", "40282527"),
  ("Protocols take about 30 minutes. Motion from breathing, heart and aorta is the main problem.", "40282527 | 35671095"),
 ]),
 ("After neoadjuvant therapy", [
  ("Main purpose of restaging: exclude progression. Up to 10% of patients develop metastases during neoadjuvant chemotherapy.", "35671095 | 35671095"),
  T(["Test", "Sensitivity for complete response", "Specificity"], [
   ["CT", "35%", "83%"], ["FDG PET/CT", "62%", "73%"], ["EUS", "1%", "99%"]], "40282527", "Pooled values: none is reliable alone"),
  ("Inflammation and fibrosis look like residual tumor on EUS.", "35671095"),
  ("PET/CT plus diffusion MRI is more accurate than PET/CT alone for primary tumor response.", "40282527"),
 ]),
 ("After esophagectomy", [
  ("Ivor Lewis: the most serious complications are anastomotic leak, conduit necrosis and pleuropulmonary complications. CT with oral contrast is preferred, but its sensitivity for leak is limited; combine it with early endoscopy.", "34654670 | 34654670"),
  T(["CT scoring for leak", "Findings", "Performance"], [
   ["Ivor Lewis (chest anastomosis)", "Extraluminal oral contrast; air at the anastomosis; fluid at the anastomosis; pneumothorax; loculated effusion", "≥3 of 5: PPV 83.3%; <3: NPV 84.4%"],
   ["Cervical anastomosis", "Mediastinal air; mediastinal fluid; wall discontinuity; fistula", "80% sensitive, 84% specific"]], "33447407 28357496"),
  ("A normal early esophagram does not exclude a leak: 27 of 55 leaks were missed at first (sensitivity 51%).", "35618049"),
  ("Recurrence at the anastomosis (7–12%): nodular or concentric wall thickening.", "35671095"),
  ("FDG PET/CT is the most sensitive test for recurrence (89–100%), but local inflammation causes false positives. Confirm with endoscopy.", "35671095 | 35671095"),
 ]),
])

chap("lr-pl", "胸腔放射｜肋膜與胸部外傷 Pleura and chest trauma", "", [
 ("Pleural effusion and infection", [
  ("About 175 mL of fluid blunts the costophrenic angle on a PA radiograph; the lateral view shows less.", "38482187"),
  ("Use late (venous-phase) contrast CT for pleural thickening.", "38482187"),
  ("Signs that favor infection: split pleura sign, dense and thickened extrapleural fat, and adjacent consolidation. Nodes >2 cm suggest another cause.", "38482187"),
  ("Empyema on CT: pleural enhancement was the most sensitive sign (84%), then thickening (68%), loculation (52%) and fat stranding (39%).", "35049844"),
 ]),
 ("Pleural malignancy", [
  ("Malignant pleural thickening: nodular, circumferential, mediastinal or >1 cm parietal. Mesothelioma encases the lung like a rind with ipsilateral volume loss.", "28845826"),
  ("Tuberculous pleurisy can also cause circumferential nodular thickening >1 cm.", "38482187"),
  ("After talc pleurodesis, FDG uptake can persist for years. Do not read it as recurrence by itself.", "38482187"),
  ("Early mesothelioma: contrast perfusion MRI had 92% sensitivity vs 56% for CT in a 58-patient study.", "38482187"),
 ]),
 ("Chest trauma", [
  ("Early killers: tension pneumothorax, tracheobronchial injury, flail chest, aortic injury, mediastinal hematoma, severe parenchymal injury.", "37500576"),
  ("Tracheobronchial injury: air leak that does not respond to chest tubes; the lung falls to the periphery (fallen lung).", "37500576"),
  ("Flail chest: at least three contiguous ribs, each broken in two or more places. Pulmonary contusion may be invisible on radiographs for the first 6 h.", "37500576"),
  ("Diaphragm rupture: collar sign and dependent viscera sign; found on the left more often than the right.", "27843541"),
 ]),
])

chap("lr-tx", "胸腔放射｜肺移植術後影像 Imaging after lung transplantation", "", [
 ("Complications by time", [
  T(["Complication", "Timing and imaging"], [
   ["Reperfusion edema", "First 48–72 h; perihilar haze to dense consolidation"],
   ["Acute rejection", "First weeks; basal perihilar ground glass, septal thickening, effusions"],
   ["Bronchial dehiscence", "CT: bronchial wall defect and air around the anastomosis"],
   ["Bronchial stenosis", "Most common airway complication; CT with reformats about 94% accurate"],
   ["Chronic rejection", "Months to years; air trapping, mosaic attenuation, bronchiectasis"],
   ["Pulmonary embolism", "Within months, up to 27% of recipients"]], "29354209"),
  ("A normal radiograph does not exclude mild acute rejection; transbronchial biopsy is the reference test.", "29354209"),
 ]),
])

chap("lr-ir", "胸腔放射｜切片、消融與栓塞 Biopsy, ablation and embolization", "", [
 ("Choosing the biopsy route", [
  ("For 10–30 mm nodules, navigational bronchoscopy matched needle biopsy for accuracy (79.0% vs 73.6%) with far less pneumothorax (3.3% vs 28.3%, VERITAS).", "40387025"),
  ("Cryobiopsy raised diagnostic yield over conventional sampling, with more moderate bleeding and pneumothorax (2% vs <1%).", "42526470"),
  T(["CT-guided lung biopsy", "Core", "FNA"], [
   ["Any complication", "38.8%", "24.0%"],
   ["Major complication", "5.7%", "4.4%"],
   ["Pneumothorax", "25.3%", "18.8%"],
   ["Pneumothorax needing intervention", "5.6%", "4.3%"],
   ["Pulmonary hemorrhage", "18.0%", "6.4%"]], "27108299"),
 ]),
 ("Lowering pneumothorax risk", [
  T(["Risk factor for pneumothorax", "Odds ratio"], [
   ["Crossing a bulla", "6.13"],
   ["Puncture site up rather than down", "4.79"],
   ["Crossing a fissure", "3.75"],
   ["Emphysema", "3.33"],
   ["More than one pleural puncture", "2.43"],
   ["Lesion ≥3 cm deep", "2.38"],
   ["Lesion <4 cm", "2.09"]], "31860329", "CT-guided lung biopsy, pooled"),
  ("Chest drains were fewer with a saline tract sealant (OR 0.11), rapid rollover to puncture side down (OR 0.34) or a blood patch (OR 0.39).", "30863965"),
  ("Tract embolization lowered pneumothorax (RR 0.59) and chest tube placement (RR 0.47). Blood patch and gelatin sponge gave similar results.", "42142830"),
 ]),
 ("Tissue for molecular testing", [
  ("Needle biopsy gave enough tissue in 89.3% of NSCLC cases, with complications in 17.3%. Repeat biopsy was not significantly worse.", "34564960"),
 ]),
 ("Ablation", [
  ("Cryoablation of early lung cancer: pooled 3-year survival 90% and pneumothorax 25%, from small single-arm studies.", "42306754"),
 ]),
 ("Hemoptysis: bronchial artery embolization", [
  ("Bronchial artery embolization is the most effective way to stop massive hemoptysis, with >75% immediate control; recurrence is common in progressive lung disease; spinal cord ischemia is rare but serious.", "19853230"),
  ("Immediate control was a median of 94.0%. Recurrence rose with time: 10.6% at 6 months, 23.0% at 1 year and 34.6% at 4–5 years.", "41286932"),
  ("Recurrence is more likely with aspergilloma, reactivated or multidrug-resistant TB, and non-bronchial collaterals.", "28703105"),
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

chap("ls-eso", "胸外｜食道癌手術與綜合治療 Esophageal cancer surgery and multimodality therapy", "Approvals and NHI coverage differ from trial populations", [
 ("First-choice treatment by stage", [
  T(["Stage", "Adenocarcinoma", "Squamous cell carcinoma"], [
   ["T1a, low risk", "Endoscopic resection", "Endoscopic resection"],
   ["T1b", "sm1 low risk: endoscopic; sm2–3 or high risk: surgery", "Surgery"],
   ["cT2N0", "Neoadjuvant therapy, then surgery (ISDE, conditional)", "Same"],
   ["Locally advanced", "Perioperative FLOT + surgery", "Neoadjuvant chemoradiotherapy + surgery"],
   ["Cervical esophagus", "Definitive chemoradiotherapy", "Definitive chemoradiotherapy"]], "41784706 41785274", "SEOM-GEMCAD-TTD 2025 unless stated"),
  ("High-risk features include vascular invasion, ulceration, grade 3 and a positive margin.", "41784706"),
  ("ISDE exceptions for cT2N0: primary surgery only if the tumor is small, well differentiated, without lymphovascular invasion and confidently staged.", "41785274"),
  ("ESMO 2025 also prefers perioperative FLOT for locally advanced adenocarcinoma. Neoadjuvant chemoradiotherapy may be considered if FLOT is unsuitable.", "39986705 | 39986705"),
 ]),
 ("Key neoadjuvant and perioperative trials", [
  T(["Trial", "Comparison", "Overall survival"], [
   ["CROSS, both histologies", "CRT + surgery vs surgery", "10-y 38% vs 25%; HR 0.70"],
   ["NEOCRTEC5010, SCC", "CRT + surgery vs surgery", "5-y 59.9% vs 49.1%; HR 0.74"],
   ["ESOPEC, adenocarcinoma", "FLOT vs CRT","3-y 57.4% vs 50.7%; HR 0.70"],
   ["JCOG1109 NExT, SCC", "DCF vs CF","3-y 72.1% vs 62.6%; HR 0.68"],
   ["MATTERHORN, gastric and junction", "FLOT ± durvalumab", "HR 0.78 with durvalumab"]], "33891478 34160577 39842010 38876133 42716074", "CRT: chemoradiotherapy. CF: cisplatin–fluorouracil. DCF: CF plus docetaxel"),
  ("CROSS regimen: weekly carboplatin–paclitaxel for five cycles with 41.4 Gy in 23 fractions.", "33891478"),
  ("ESOPEC: FLOT cut distant recurrence (3-year 31.5% vs 47.2%); locoregional recurrence was similar.", "40632972"),
  ("NExT: adding radiotherapy to cisplatin–fluorouracil did not significantly improve survival (3-year 68.3% vs 62.6%). The triplet caused more febrile neutropenia (16% vs 1%).", "38876133 | 38876133"),
  ("ESCORT-NEO, SCC: camrelizumab plus chemotherapy raised pathologic complete response to 28.0% and 15.4%, vs 4.7% with chemotherapy. Event-free survival was not yet mature.", "38956195 | 38956195"),
 ]),
 ("Residual tumor, complete response and unresectable disease", [
  ("CheckMate 577: residual tumor after chemoradiotherapy and resection. Adjuvant nivolumab for up to 1 year doubled median disease-free survival (22.4 vs 11.0 months; HR 0.69).", "33789008 | 33789008"),
  ("A matched Dutch cohort found better 2-year survival with adjuvant nivolumab (66.8% vs 58.8%); this is observational.", "40985858"),
  ("SANO: with clinical complete response after chemoradiotherapy, active surveillance was non-inferior to surgery at 2 years (survival 74% vs 71%). Longer follow-up is still needed.", "40112851 | 40112851"),
  ("After definitive chemoradiotherapy without surgery: endoscopy, biopsy and PET/CT every 3 months; salvage surgery is for selected patients (SEOM 2025).", "41784706"),
  ("Definitive chemoradiotherapy dose for SCC: a phase 3 trial supports 50 Gy, not routine escalation to 60 Gy.", "42442129"),
  ("SKYSCRAPER-07, unresectable SCC after definitive chemoradiotherapy: the primary endpoint was not met with atezolizumab plus tiragolumab. Atezolizumab alone vs placebo gave OS HR 0.69 (descriptive).", "42628839 | 42628839"),
 ]),
 ("First-line therapy for advanced SCC", [
  T(["Trial", "Regimen vs chemotherapy", "Overall survival"], [
   ["CheckMate 648, 5 years", "Nivolumab + chemotherapy", "HR 0.77 all; 0.62 if PD-L1 ≥1%"],
   ["CheckMate 648, 5 years", "Nivolumab + ipilimumab", "HR 0.77 all; 0.62 if PD-L1 ≥1%"],
   ["KEYNOTE-590, SCC subgroup", "Pembrolizumab + chemotherapy", "12.6 vs 9.8 mo; HR 0.72"],
   ["SKYSCRAPER-08", "Tiragolumab + atezolizumab + chemotherapy", "15.7 vs 11.1 mo; HR 0.70"]], "42575473 34454674 41449142"),
  ("KEYNOTE-590: the gain was largest in SCC with PD-L1 CPS ≥10 (13.9 vs 8.8 months; HR 0.57).", "34454674"),
  ("ESMO 2025: tislelizumab plus chemotherapy is also a first-line option when PD-L1 TAP is ≥5%. After platinum–fluoropyrimidine, tislelizumab or nivolumab alone is recommended.", "39986705 | 39986705"),
 ]),
 ("Operation", [
  ("Ivor Lewis (chest anastomosis) suits middle and distal tumors. McKeown (cervical anastomosis) suits upper thoracic tumors.", "41784706 | 41784706"),
  T(["Trial", "Comparison", "Result"], [
   ["MIRO", "Hybrid vs open", "Major complications 36% vs 64%; major pulmonary 18% vs 30%"],
   ["ROBOT", "Robotic vs open", "Surgery-related complications 59% vs 80%"],
   ["RAMIE, SCC", "Robotic vs thoracoscopic", "5-y OS 69.4% vs 56.2%; non-inferior"],
   ["Robotic vs MIE, adenocarcinoma", "Robotic vs conventional minimally invasive", "Median 36 vs 32 nodes; similar complications"]], "30625052 30308612 41932350 42814447"),
  ("ICG fluorescence to check conduit perfusion was linked to fewer leaks and less graft necrosis (OR 0.30).", "31080655"),
  ("Pyloroplasty: pneumonia or leak needing surgery within 30 days was 18% with vs 27% without; the trial stopped early.", "41413794"),
 ]),
 ("Recovery and palliation", [
  ("After McKeown minimally invasive surgery, oral feeding from day 1 was non-inferior to day 7 for complications (30.0% vs 32.9%).", "28549015"),
  ("Pain control: paravertebral block was not superior to epidural for recovery on day 3. Epidural needed more vasopressor support on day 1 (38.3% vs 13.3%).", "39360422 | 39360422"),
  ("Malignant dysphagia: partially or fully covered metal stents are recommended; brachytherapy is a valid alternative when longer survival is expected (ESGE 2021).", "33930932"),
  ("ESGE advises against stenting as a bridge to surgery or before chemoradiotherapy. A feeding tube is preferable.", "33930932 | 33930932"),
  ("Malignant fistula to the airway: seal with an esophageal metal stent (ESGE).", "33930932"),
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
