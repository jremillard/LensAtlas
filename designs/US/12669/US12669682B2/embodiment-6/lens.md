# Camera lens, 6 elements, 12.66 mm, f/1.92

- lens: US12669682B2/embodiment-6
- source: US12669682B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.66
- f_number: 1.92
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 12.66 mm at f/1.92, with a half field of 22.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.507 | air | stop |
| 2 | 4.115 | 2.2 | 1.626 / 35.7 | element 1, asphere |
| 3 | -17.1571 | 0.05 | air | asphere |
| 4 | 9.1105 | 0.482 | 1.697 / 16.3 | element 2, asphere |
| 5 | 2.9066 | 1.514 | air | asphere |
| 6 | -20.4382 | 0.435 | 1.639 / 23.5 | element 3, asphere |
| 7 | -12.5 | -0.039 | air | asphere |
| 8 | infinity | 0.348 | air |  |
| 9 | 24.3967 | 0.722 | 1.669 / 19.5 | element 4, asphere |
| 10 | -34.0311 | 0.289 | air | asphere |
| 11 | -2.0905 | 0.35 | 1.587 / 28.3 | element 5, asphere |
| 12 | -3.7074 | 0.245 | air | asphere |
| 13 | 3.6684 | 0.804 | 1.562 / 44.6 | element 6, asphere |
| 14 | 5.5595 | 4.76 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0756516 | -2.54310896E-05 | 1.73699518E-04 | -6.05278276E-05 | 4.15267091E-06 | 2.48890094E-06 | -7.32107683E-07 | 8.52026781E-08 |
| 3 | -99 | 1.46397604E-02 | -9.95906682E-03 | 4.41150421E-03 | -1.25474707E-03 | 2.29894111E-04 | -2.70097374E-05 | 1.9637883E-06 |
| 4 | 6.51225 | -1.07045746E-02 | 5.11510314E-04 | -3.45259462E-03 | 3.86760759E-03 | -2.06644049E-03 | 6.71801055E-04 | -1.44174217E-04 |
| 5 | 0.0380017 | -3.18043822E-02 | 8.70989211E-03 | -5.85167545E-03 | 3.47459735E-03 | -1.39546106E-03 | 3.44200646E-04 | -4.70857663E-05 |
| 6 | 25.9596 | 6.54167765E-04 | -3.96597122E-03 | -2.06406923E-03 | 5.11602469E-03 | -4.30737313E-03 | 2.10778258E-03 | -6.52731525E-04 |
| 7 | -99 | -4.92866815E-03 | -1.5446602E-02 | 1.61090554E-02 | -8.82449707E-03 | 2.99209568E-03 | -6.04269563E-04 | 5.78458323E-05 |
| 9 | 56.2421 | -8.9158844E-03 | -2.06700222E-02 | 2.29007009E-02 | -1.31920669E-02 | 5.09100938E-03 | -1.36359506E-03 | 2.38855899E-04 |
| 10 | -99 | -6.57743218E-03 | -2.48612651E-02 | 1.87234426E-02 | -5.24911642E-03 | -3.91836641E-04 | 9.07498907E-04 | -3.8771306E-04 |
| 11 | -1.32417 | 6.26011539E-02 | -6.27364268E-02 | 6.69638134E-02 | -4.71805277E-02 | 2.27363392E-02 | -7.73444813E-03 | 1.87053485E-03 |
| 12 | -1.17282 | -2.10272262E-02 | 3.92484708E-02 | -1.66651761E-02 | 4.24972195E-03 | -1.27516786E-03 | 5.63586048E-04 | -1.90536455E-04 |
| 13 | 0.0748816 | -1.05908653E-01 | 6.37985345E-02 | -3.68067523E-02 | 1.64202229E-02 | -5.46100729E-03 | 1.33788889E-03 | -2.38041019E-04 |
| 14 | 0.747913 | -3.8071841E-02 | 9.48560813E-03 | -2.83457232E-03 | 7.90486885E-04 | -2.01913968E-04 | 4.49100703E-05 | -7.9846415E-06 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | -4.62859856E-09 | 9.17484816E-11 | 0 | 0 | 0 |
| 3 | -8.04821541E-08 | 1.42184157E-09 | 0 | 0 | 0 |
| 4 | 2.09812109E-05 | -2.05832327E-06 | 1.30759206E-07 | -4.86787617E-09 | 8.07501545E-11 |
| 5 | 2.08777981E-06 | 3.13226962E-07 | -4.7810464E-08 | 1.960222E-09 | 0 |
| 6 | 1.30106706E-04 | -1.6207272E-05 | 1.1478625E-06 | -3.52390631E-08 | 0 |
| 7 | 1.54878727E-06 | -8.63820757E-07 | 5.56811344E-08 | 0 | 0 |
| 9 | -2.43980657E-05 | 1.0912639E-06 | 0 | 0 | 0 |
| 10 | 9.24894599E-05 | -1.31376185E-05 | 1.03201442E-06 | -3.44249562E-08 | 0 |
| 11 | -3.1852071E-04 | 3.7218632E-05 | -2.83491284E-06 | 1.26579841E-07 | -2.5101204E-09 |
| 12 | 4.04980912E-05 | -5.37564242E-06 | 4.36909398E-07 | -1.99901312E-08 | 3.95734752E-10 |
| 13 | 3.01528449E-05 | -2.63472287E-06 | 1.5030901E-07 | -5.02400268E-09 | 7.44684358E-11 |
| 14 | 1.04835014E-06 | -9.53629013E-08 | 5.5990101E-09 | -1.88478063E-10 | 2.72861196E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.66 | mm | 0.0506 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.52 | mm | 0.0442 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.32 | mm | 0.0506 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 49.34 | mm | 0.395 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.34 | mm | 0.171 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.87 | mm | 0.071 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.65 | mm | 0.133 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
