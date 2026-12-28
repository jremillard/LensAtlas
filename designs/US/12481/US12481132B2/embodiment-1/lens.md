# Miniature camera lens, 7 elements, 6.07 mm, f/1.72

- lens: US12481132B2/embodiment-1
- source: US12481132B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 1.72
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 6.07 mm at f/1.72, with a half field of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.736 | air | stop |
| 2 | 2.3402 | 0.733 | 1.589 / 61.2 | element 1, asphere |
| 3 | 4.5976 | 0.255 | air | asphere |
| 4 | 6.1099 | 0.221 | 1.686 / 18.4 | element 2, asphere |
| 5 | 3.9172 | 0.092 | air | asphere |
| 6 | 6.4062 | 0.587 | 1.544 / 56 | element 3, asphere |
| 7 | -45.6859 | 0.106 | air | asphere |
| 8 | infinity | 0.323 | air |  |
| 9 | 692.6119 | 0.273 | 1.686 / 18.4 | element 4, asphere |
| 10 | 16.0573 | -0.263 | air | asphere |
| 11 | infinity | 0.578 | air |  |
| 12 | -38.3167 | 0.412 | 1.587 / 28.3 | element 5, asphere |
| 13 | -21.0516 | 0.466 | air | asphere |
| 14 | 1.996 | 0.342 | 1.562 / 44.6 | element 6, asphere |
| 15 | 2.6494 | 1.235 | air | asphere |
| 16 | -4.965 | 0.717 | 1.534 / 56 | element 7, asphere |
| 17 | 6.0871 | 0.715 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.351117154E-02 | 7.600272434E-02 | -2.500052668E-01 | 5.126384719E-01 | -6.923527792E-01 | 6.346640474E-01 | -4.004774883E-01 |
| 3 | 0 | -1.631157534E-04 | 1.37415357E-02 | -4.139706764E-02 | 6.993694911E-02 | -6.881642474E-02 | 4.160340778E-02 | -1.492225714E-02 |
| 4 | 0 | -1.179139629E-02 | -1.887024688E-02 | 5.36960837E-02 | -9.05698459E-02 | 1.180139876E-01 | -1.119549713E-01 | 7.468326615E-02 |
| 5 | 0 | -1.648723158E-02 | 3.186719105E-02 | -1.624141857E-01 | 4.024504217E-01 | -5.650496108E-01 | 4.837495356E-01 | -2.534323754E-01 |
| 6 | 0 | -6.84275752E-03 | 6.966079543E-02 | -3.083681976E-01 | 7.548151282E-01 | -1.144178414E+00 | 1.129723136E+00 | -7.387270067E-01 |
| 7 | 0 | -2.058862397E-02 | 1.116418003E-01 | -6.584020335E-01 | 2.23188437E+00 | -4.743568726E+00 | 6.677560874E+00 | -6.390564135E+00 |
| 9 | 0 | -6.274974039E-02 | -5.529109596E-02 | 3.951808038E-01 | -1.409408765E+00 | 3.047093779E+00 | -4.341862877E+00 | 4.228947047E+00 |
| 10 | 0 | -9.619299771E-02 | 2.462180036E-01 | -9.478017326E-01 | 2.519100828E+00 | -4.71019576E+00 | 6.254766849E+00 | -5.938420015E+00 |
| 12 | 0 | -9.51151828E-02 | 1.701295424E-01 | -1.89425996E-01 | -1.323458387E-01 | 8.424527642E-01 | -1.493851417E+00 | 1.552542236E+00 |
| 13 | 0 | -1.35353332E-01 | 1.368819379E-01 | -6.960115401E-02 | -1.011620318E-01 | 2.64683655E-01 | -2.919854124E-01 | 1.960514568E-01 |
| 14 | -0.994702 | -1.066735197E-01 | 2.534545919E-02 | 4.971900036E-03 | -2.000502548E-02 | 1.627323578E-02 | -7.21263825E-03 | 1.988191827E-03 |
| 15 | -0.842674 | -4.208947489E-02 | -2.375436989E-02 | 3.577755576E-02 | -3.173880218E-02 | 1.841489747E-02 | -7.170867414E-03 | 1.927915196E-03 |
| 16 | 0 | -6.578968701E-02 | 2.841328647E-02 | -1.092509362E-02 | 4.351394133E-03 | -2.0426883E-03 | 8.039780952E-04 | -2.143305718E-04 |
| 17 | 0 | -7.432459527E-02 | 3.549697708E-02 | -1.733936165E-02 | 7.292363194E-03 | -2.41514407E-03 | 5.953293986E-04 | -1.071175268E-04 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 1.737737818E-01 | -5.087227423E-02 | 9.589065972E-03 | -1.04999559E-03 | 5.072225701E-05 | 0 | 0 |
| 3 | 2.694793599E-03 | -6.759078176E-06 | -8.688225342E-05 | 1.100925953E-05 | 0 | 0 | 0 |
| 4 | -3.357781135E-02 | 9.566853995E-03 | -1.548240812E-03 | 1.078970962E-04 | 0 | 0 | 0 |
| 5 | 7.885512801E-02 | -1.33424058E-02 | 9.430511583E-04 | 0 | 0 | 0 | 0 |
| 6 | 3.203319296E-01 | -8.946288413E-02 | 1.468249636E-02 | -1.080414591E-03 | 0 | 0 | 0 |
| 7 | 4.180366279E+00 | -1.839704787E+00 | 5.205608837E-01 | -8.548150742E-02 | 6.185670588E-03 | 0 | 0 |
| 9 | -2.837142486E+00 | 1.290065635E+00 | -3.795744533E-01 | 6.514566274E-02 | -4.947202351E-03 | 0 | 0 |
| 10 | 4.032080131E+00 | -1.938410401E+00 | 6.432555207E-01 | -1.399413301E-01 | 1.793525747E-02 | -1.024887842E-03 | 0 |
| 12 | -1.060334889E+00 | 4.902884254E-01 | -1.524305127E-01 | 3.056911193E-02 | -3.575566152E-03 | 1.854325443E-04 | 0 |
| 13 | -8.636933133E-02 | 2.535126725E-02 | -4.877170741E-03 | 5.848546738E-04 | -3.909925281E-05 | 1.088039921E-06 | 0 |
| 14 | -3.548196062E-04 | 4.097167451E-05 | -2.925916684E-06 | 1.125177833E-07 | -1.280606908E-09 | -3.059625798E-11 | 0 |
| 15 | -3.647076897E-04 | 4.895350306E-05 | -4.645311504E-06 | 3.054883851E-07 | -1.329007074E-08 | 3.45351298E-10 | -4.075189106E-12 |
| 16 | 3.814824811E-05 | -4.625989666E-06 | 3.856442022E-07 | -2.183565153E-08 | 8.04602444E-10 | -1.74406836E-11 | 1.690025089E-13 |
| 17 | 1.400944425E-05 | -1.325952264E-06 | 8.969222757E-08 | -4.220556759E-09 | 1.310769923E-10 | -2.413067516E-12 | 1.992951009E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.22 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.59 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.37 | mm | 0.083 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -23.96 | mm | 0.192 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 78.87 | mm | 0.631 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.12 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.01 | mm | 0.0401 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
