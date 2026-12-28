# Miniature camera lens, 7 elements, 4.889 mm, f/1.75

- lens: US11347030B2/table-25
- source: US11347030B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.889
- f_number: 1.75
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple Inc. from the patent "Imaging lens system". It has 7 elements and
14 aspheric surfaces. The focal length is 4.889 mm at f/1.75, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.799 | 0.515 | 1.678 / 55.3 | element 1, asphere |
| 2 | 7.957 | 0.156 | air | asphere |
| 3 | infinity | -0.116 | air | stop |
| 4 | 8.824 | 0.495 | 1.545 / 56 | element 2, asphere |
| 5 | -38.936 | 0.061 | air | asphere |
| 6 | 4.785 | 0.3 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.687 | 0.584 | air | asphere |
| 8 | 62.271 | 0.458 | 1.545 / 56 | element 4, asphere |
| 9 | -6.395 | 0.3 | air | asphere |
| 10 | -1.624 | 0.33 | 1.671 / 19.5 | element 5, asphere |
| 11 | -2.198 | 0.176 | air | asphere |
| 12 | 2.137 | 0.6 | 1.545 / 56 | element 6, asphere |
| 13 | 2.921 | 0.63 | air | asphere |
| 14 | 3.564 | 0.574 | 1.545 / 56 | element 7, asphere |
| 15 | 1.969 | 0.248 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.589 | air |  |
| 18 | infinity | -0.003659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.87841E-02 | 1.20615E-02 | -2.44465E-02 | 1.18127E-02 | -1.63924E-03 | 0 | 0 |
| 2 | 0 | -7.74463E-02 | 1.28363E-02 | 2.3684E-02 | -1.49048E-02 | 3.22003E-03 | 0 | 0 |
| 4 | 0 | -3.2285E-02 | -1.6039E-02 | 7.76458E-02 | -5.07699E-02 | 1.27979E-02 | -9.98944E-04 | 0 |
| 5 | 0 | 1.70938E-02 | -1.63784E-02 | -5.57964E-03 | 4.23043E-03 | -7.34848E-04 | 8.74525E-05 | 0 |
| 6 | 0 | -6.96462E-02 | 3.0036E-02 | -1.11213E-02 | 3.85523E-03 | 1.27146E-03 | -5.84598E-04 | 0 |
| 7 | 0 | -8.41529E-02 | 5.68837E-02 | -3.42487E-02 | 2.10999E-02 | -7.07483E-03 | 1.16314E-03 | 0 |
| 8 | 0 | -3.8886E-02 | -1.27338E-02 | 3.64131E-03 | -6.00617E-03 | 1.75852E-03 | 5.6539E-04 | 0 |
| 9 | 0 | -4.47361E-02 | 4.72656E-02 | -6.94547E-02 | 5.11704E-02 | -1.93692E-02 | 2.99051E-03 | 0 |
| 10 | 0 | 9.00794E-02 | -5.06815E-04 | -3.69265E-02 | 5.39105E-02 | -2.94572E-02 | 7.41675E-03 | -7.16588E-04 |
| 11 | 0 | 1.17886E-02 | -3.59261E-03 | 1.23897E-02 | -9.22268E-03 | 5.53239E-03 | -1.76962E-03 | 2.1052E-04 |
| 12 | -1 | -7.23946E-02 | 1.63035E-02 | -8.32292E-03 | 2.27821E-03 | -3.35075E-04 | 3.00073E-05 | -1.28586E-06 |
| 13 | 0 | -1.61905E-02 | -1.44504E-02 | 4.9319E-03 | -1.05531E-03 | 1.38287E-04 | -9.09815E-06 | 1.96984E-07 |
| 14 | -1 | -1.37976E-01 | 4.28089E-02 | -8.45973E-03 | 1.15443E-03 | -1.00644E-04 | 4.94238E-06 | -1.03363E-07 |
| 15 | -1 | -1.47241E-01 | 5.31172E-02 | -1.60379E-02 | 3.35399E-03 | -4.40049E-04 | 3.42149E-05 | -1.43279E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 2.47956E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.889 | mm | 0.0196 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
