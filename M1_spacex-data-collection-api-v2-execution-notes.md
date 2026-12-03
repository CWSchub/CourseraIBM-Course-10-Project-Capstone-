# Execution notes for the SpaceX API data collection lab

Companion to [M1_spacex-data-collection-api-v2.ipynb](./M1_spacex-data-collection-api-v2.ipynb). These notes describe the outputs saved in the notebook. **Cell** means the position counted from 1, including Markdown cells. **In[…]** is the saved Jupyter execution label, which can change when a cell is rerun.

The live launch request returned HTTP 522. IBM’s static snapshot then loaded successfully, allowing the notebook to prepare the launch records. Four separate live lookups subsequently failed while decoding their responses. Those four failures are what blocked construction of the enriched table.

## 1. HTTP 522 on the live launch request

| Cell | What happened |
|---|---|
| 25 · In[6] | Defines the launch URL using `/4/launches/past`. The intended v4 route is `/v4/launches/past`. Defining a URL makes no request. The saved response does not establish that the path typo caused the timeout. |
| 26 · In[7] | `requests.get(spacex_url)` returned a response with status **522**. The cell displays the HTTP status because it does not call `raise_for_status()`. |
| 28 · In[8] | Printing the response body revealed an HTML page titled “522: Connection timed out”. The print statement succeeded; the body contained an error page instead of launch records. |

**Where execution recovered.** Cells 32, 34, 35 and 37 (In[9]–In[12]) define the IBM snapshot URL, fetch it, display **200**, and normalise its JSON. Cells 39, 40 and 42 inspect and filter those records. The 200 belongs to the IBM snapshot request. It says nothing about availability of the live detail endpoints below.

## 2. Four JSON decoding errors during live enrichment

Each helper calls `requests.get(...).json()` directly. Its function definition succeeds. The exception appears later, when the function is called and the response cannot be parsed as JSON. All four saved tracebacks report `JSONDecodeError: Expecting value: line 1 column 1 (char 0)`. The notebook does not save the individual HTTP statuses or bodies for these four requests, so only the launch request in cell 26 has a confirmed 522 in this notebook.

| Helper definition | Call that raised the error | Data affected |
|---|---|---|
| 17 · In[2] | 48 · In[20], `getBoosterVersion(data)` | Rocket names. Cell 50 · In[21] returns `[]`, confirming that no booster versions were appended. |
| 19 · In[3] | 52 · In[22], `getLaunchSite(data)` | Launch-site names, latitudes and longitudes. |
| 21 · In[4] | 53 · In[23], `getPayloadData(data)` | Payload masses and target orbits. |
| 23 · In[5] | 54 · In[24], `getCoreData(data)` | Core block, reuse count and serial number. An exception also interrupts the loop before it can finish appending the landing fields taken from the launch snapshot itself. |

Cells 44 and 46 (In[18] and In[19]) initialise and inspect the empty lists **before** the calls. An empty list there is expected. Cell 50 shows the consequential empty list **after** the rocket lookup. For diagnosis on a future run, inspecting each response’s status and content type before calling `.json()` would distinguish an HTTP failure from a malformed successful response.

## 3. Unequal column lengths prevent DataFrame construction

- **Cell 56 · In[25]** successfully creates `launch_dict`. Python allows its values to be lists of different lengths. Flight numbers and dates come from the snapshot; enrichment lists may be empty or incomplete.
- **Cell 58 · In[28]** raises `ValueError: All arrays must be of the same length` at `pd.DataFrame(launch_dict)`. Pandas needs one value per launch in every column. The failed assignment leaves `data_df` undefined.

## 4. Missing DataFrames cause four downstream NameErrors

| Missing variable | Affected cell | Intended operation |
|---|---|---|
| `data_df` | 60 · In[29] | Preview the enriched table with `.head()`. |
| `data_df` | 63 · In[31] | Filter for Falcon 9. The right-hand side fails, so this cell never assigns `data_falcon9`. |
| `data_falcon9` | 65 · In[32] | Renumber the filtered flights and display the result. |
| `data_falcon9` | 68 · In[33] | Count missing values in the filtered table. |

These cells display saved exceptions. Rerunning them independently cannot restore the missing inputs.

## 5. Payload imputation and CSV export were not demonstrated

- **Cell 72 · In[ ]** has no saved execution count or output. In the state above, the mean calculation would encounter the same missing `data_falcon9`. There is also an independent issue: even with a valid table, `.replace(np.nan, meanPMass)` returns a new Series. To retain the replacement, assign it back: `data_falcon9['PayloadMass'] = data_falcon9['PayloadMass'].replace(np.nan, meanPMass)`. This requires at least one observed mass to calculate a usable mean.
- **Cells 73–75** are instructional Markdown describing the expected result and proposed export. **Cell 76** shows `to_csv(...)` as Markdown. There is no executable export cell or saved evidence of a CSV produced by this run. The next lab uses IBM’s supplied dataset.

The saved notebook therefore demonstrates snapshot retrieval, parsing and launch filtering. It preserves the failure evidence for live enrichment and the exact point where the later pandas exercises lost their input.
