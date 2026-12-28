# Camera lens, 6 elements, 12 mm, f/2.18

- lens: US12669682B2/embodiment-10
- source: US12669682B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12
- f_number: 2.18
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 12 mm at f/2.18, with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.93 | 1.898 | 1.535 / 56.3 | element 1, asphere |
| 2 | 30.5439 | 0.07 | air | asphere |
| 3 | 4.7983 | 0.42 | 1.66 / 20.4 | element 2, asphere |
| 4 | 2.784 | 0.634 | air | asphere |
| 5 | infinity | -0.065 | air | stop |
| 6 | 8.944 | 0.724 | 1.544 / 56 | element 3, asphere |
| 7 | 14.0231 | 0.533 | air | asphere |
| 8 | 13.4708 | 0.906 | 1.68 / 18.2 | element 4, asphere |
| 9 | 26.1414 | -0.277 | air | asphere |
| 10 | infinity | 1.465 | air |  |
| 11 | -1.3629 | 0.448 | 1.587 / 28.3 | element 5, asphere |
| 12 | -1.7912 | 0.037 | air | asphere |
| 13 | 3.6377 | 0.903 | 1.544 / 56 | element 6, asphere |
| 14 | 5.4664 | 4.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.728 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.303363 | 6.84358197E-04 | 1.63568613E-05 | -4.71370012E-05 | 2.74019585E-05 | -9.36947788E-06 | 1.99120261E-06 | -2.67845595E-07 |
| 2 | 0 | 1.54901008E-03 | 2.40422766E-03 | -3.67963558E-03 | 2.70903387E-03 | -1.27144876E-03 | 4.0527472E-04 | -8.98960479E-05 |
| 3 | 0 | -2.01518786E-02 | 8.14119202E-03 | -6.56745106E-03 | 4.69766312E-03 | -2.37632173E-03 | 8.41829262E-04 | -2.10413706E-04 |
| 4 | 0 | -2.97632692E-02 | 6.54941342E-03 | -3.79536714E-03 | 2.75294902E-03 | -1.68468836E-03 | 7.43403909E-04 | -2.27395929E-04 |
| 6 | 3.75784 | -7.15153602E-03 | 2.31274161E-04 | 4.63114777E-06 | -2.89072791E-06 | -6.72836057E-05 | 6.84515208E-05 | -3.18533604E-05 |
| 7 | -30.2787 | -1.0511122E-02 | 4.35665396E-04 | 1.16200289E-03 | -1.28429103E-03 | 7.44063769E-04 | -2.73341408E-04 | 6.43531033E-05 |
| 8 | 8.78877 | -1.69555883E-02 | 4.92484566E-04 | 1.72239012E-05 | -3.55050553E-05 | -2.00521101E-05 | 1.65322579E-05 | -5.52492947E-06 |
| 9 | 67.4223 | -1.57884382E-02 | 2.84780999E-04 | -9.43457866E-04 | 9.68586451E-04 | -6.33692963E-04 | 2.64074258E-04 | -7.28132772E-05 |
| 11 | -0.992722 | 9.0944689E-02 | -1.00377739E-01 | 9.47485421E-02 | -7.05668788E-02 | 3.99776592E-02 | -1.65909582E-02 | 4.92653956E-03 |
| 12 | -1.00891 | 3.12509407E-02 | -2.86212785E-02 | 2.89556286E-02 | -2.15410317E-02 | 1.18596585E-02 | -4.6847688E-03 | 1.31589276E-03 |
| 13 | -0.0040143 | -6.6612104E-02 | 3.28273036E-02 | -1.66480442E-02 | 6.65790438E-03 | -2.01105516E-03 | 4.48591664E-04 | -7.28722361E-05 |
| 14 | 0.211706 | -3.47175649E-02 | 1.12969636E-02 | -4.59114902E-03 | 1.59253311E-03 | -4.32225121E-04 | 8.81394828E-05 | -1.32559745E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 1 | 2.1922673E-08 | -1.00694239E-09 | 2.02452495E-11 | 0 | 0 |
| 2 | 1.38864593E-05 | -1.46412371E-06 | 1.00410932E-07 | -4.03599821E-09 | 7.21354695E-11 |
| 3 | 3.68835898E-05 | -4.4287058E-06 | 3.46485426E-07 | -1.58971519E-08 | 3.24155116E-10 |
| 4 | 4.66351938E-05 | -6.097038E-06 | 4.58718569E-07 | -1.50891871E-08 | 0 |
| 6 | 8.39994713E-06 | -1.29200162E-06 | 1.08467972E-07 | -3.82374123E-09 | 0 |
| 7 | -9.33432125E-06 | 7.56285316E-07 | -2.61059762E-08 | 0 | 0 |
| 8 | 9.60851093E-07 | -6.79079784E-08 | 0 | 0 | 0 |
| 9 | 1.3246634E-05 | -1.51765804E-06 | 9.95321538E-08 | -2.94865099E-09 | 0 |
| 11 | -1.02228497E-03 | 1.42626876E-04 | -1.24529962E-05 | 5.87297134E-07 | -1.01662393E-08 |
| 12 | -2.60377839E-04 | 3.54423849E-05 | -3.15579728E-06 | 1.65323926E-07 | -3.85992519E-09 |
| 13 | 8.47116878E-06 | -6.84010514E-07 | 3.63372414E-08 | -1.13904968E-09 | 1.59211303E-11 |
| 14 | 1.44409982E-06 | -1.10677669E-07 | 5.65689965E-09 | -1.73114089E-10 | 2.40085076E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.23 | mm | 0.0658 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.96 | mm | 0.0877 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.22 | mm | 0.346 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.72 | mm | 0.318 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.83 | mm | 0.127 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.03 | mm | 0.136 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
