# Camera lens, 6 elements, 11.9 mm, f/1.89

- lens: US12669682B2/embodiment-2
- source: US12669682B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.9
- f_number: 1.89
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.9 mm at f/1.89, with a half field of 23.3 degrees.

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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.564 | air | stop |
| 2 | 3.8087 | 2.2 | 1.544 / 56 | element 1, asphere |
| 3 | -40 | 0.059 | air | asphere |
| 4 | 6.3003 | 0.5 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.5942 | 0.62 | air | asphere |
| 6 | 7.4842 | 0.651 | 1.562 / 44.6 | element 3, asphere |
| 7 | 11.7356 | 0.109 | air | asphere |
| 8 | infinity | 0.62 | air |  |
| 9 | -12.7706 | 0.513 | 1.66 / 20.4 | element 4, asphere |
| 10 | -9.8039 | -0.551 | air | asphere |
| 11 | infinity | 1.239 | air |  |
| 12 | -1.4717 | 0.356 | 1.587 / 28.3 | element 5, asphere |
| 13 | -1.8118 | 0.074 | air | asphere |
| 14 | 3.6 | 0.76 | 1.587 / 28.3 | element 6, asphere |
| 15 | 4.6122 | 0.314 | air | asphere |
| 16 | infinity | 4 | air |  |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 1.026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.255637 | 4.61301885E-04 | 1.42430027E-04 | -9.45741875E-05 | 4.2019772E-05 | -1.0470213E-05 | 1.45009837E-06 | -9.04742044E-08 |
| 3 | -99 | 5.42893473E-03 | 2.80774075E-03 | -5.17100378E-03 | 3.62638136E-03 | -1.60951822E-03 | 4.88827717E-04 | -1.03631238E-04 |
| 4 | 0.198664 | -1.73527945E-02 | 9.46285081E-03 | -7.33888628E-03 | 3.94777744E-03 | -1.47792529E-03 | 3.83069185E-04 | -6.69536889E-05 |
| 5 | -0.0595834 | -3.04084824E-02 | 8.65771523E-03 | -4.14438102E-03 | 1.75071814E-03 | -9.06161822E-04 | 4.61325685E-04 | -1.75814576E-04 |
| 6 | 1.91515 | -7.66570103E-03 | -6.62911326E-06 | 6.71409044E-05 | 7.31395523E-04 | -9.28210061E-04 | 5.65614421E-04 | -2.08244804E-04 |
| 7 | -7.64128 | -1.11020271E-02 | 2.6919966E-03 | -4.32737253E-03 | 4.54775856E-03 | -2.8387685E-03 | 1.1299588E-03 | -2.90635409E-04 |
| 9 | -64.3672 | -1.55640755E-02 | -3.28764803E-03 | 3.56935631E-03 | -2.48413403E-03 | 1.26682209E-03 | -4.46465151E-04 | 9.45680007E-05 |
| 10 | -76.7524 | -1.78968045E-02 | -2.87845182E-03 | 5.1209166E-03 | -3.85667571E-03 | 1.72464473E-03 | -3.59280639E-04 | -4.79541196E-05 |
| 12 | -1.06898 | 1.09679632E-01 | -1.27272903E-01 | 1.21866207E-01 | -9.10913276E-02 | 5.24195057E-02 | -2.24829426E-02 | 7.00525124E-03 |
| 13 | -1.05309 | 3.7374924E-02 | -4.4359675E-02 | 5.08560411E-02 | -4.25102603E-02 | 2.60730116E-02 | -1.14246611E-02 | 3.52341394E-03 |
| 14 | 0.0331464 | -8.60291893E-02 | 4.28258749E-02 | -2.08374868E-02 | 8.01911003E-03 | -2.34687905E-03 | 5.1121089E-04 | -8.13593184E-05 |
| 15 | -0.325159 | -4.74766378E-02 | 1.55862882E-02 | -5.90554437E-03 | 1.99399846E-03 | -5.56888783E-04 | 1.21848425E-04 | -2.0088838E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | -1.57268265E-09 | 5.3068458E-10 | -2.12324458E-11 | 0 | 0 |
| 3 | 1.53123266E-05 | -1.54519743E-06 | 1.01498329E-07 | -3.91028867E-09 | 6.70204113E-11 |
| 4 | 7.48093485E-06 | -4.66311698E-07 | 8.02370766E-09 | 7.27721285E-10 | -3.36034544E-11 |
| 5 | 4.43773367E-05 | -6.96885376E-06 | 6.17147008E-07 | -2.35261639E-08 | 0 |
| 6 | 4.82820479E-05 | -6.9264606E-06 | 5.67169192E-07 | -2.04198644E-08 | 0 |
| 7 | 4.66168198E-05 | -4.21702123E-06 | 1.63413108E-07 | 0 | 0 |
| 9 | -1.06763469E-05 | 4.96258115E-07 | 0 | 0 | 0 |
| 10 | 4.67393784E-05 | -1.11170242E-05 | 1.20435734E-06 | -5.10903313E-08 | 0 |
| 12 | -1.55348564E-03 | 2.39080384E-04 | -2.44150729E-05 | 1.50155497E-06 | -4.2542487E-08 |
| 13 | -7.52521776E-04 | 1.08379271E-04 | -1.00151816E-05 | 5.35425773E-07 | -1.25826638E-08 |
| 14 | 9.27231752E-06 | -7.35198519E-07 | 3.85463281E-08 | -1.20453407E-09 | 1.70460574E-11 |
| 15 | 2.41593398E-06 | -2.04030231E-07 | 1.14056599E-08 | -3.7746602E-10 | 5.58200048E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.51 | mm | 0.0521 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.29 | mm | 0.0583 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.85 | mm | 0.279 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 59.83 | mm | 0.479 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.79 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.86 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
