# Miniature camera lens, 5 elements, 2.84 mm

- lens: US8000037B2/table-21
- source: US8000037B2
- example: Table 21, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.84 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 0.82.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.956564479 | 0.35 | 1.48749 / 70.45 | element 1, asphere |
| 2 | -5.485715072 | 0.658758 | 1.80518 / 25.4321 | element 2 |
| 3 | -49.16122067 | 0.283661 | air | asphere |
| 4 | -9.825402727 | 0.541499 | 1.80518 / 25.4321 | element 3, asphere |
| 5 | 20.86618697 | 0.777696 | air | asphere |
| 6 | -1.361484527 | 0.05 | 1.5737 / 29 | element 4, asphere |
| 7 | infinity | 0.3 | 1.48749 / 70.44 | filter or cover glass |
| 8 | infinity | 0.13 | 1.5737 / 29 | element 5 |
| 9 | -3.606013582 | 0.077602 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1962 | -5.936E-02 | -2.967E-01 | 1.136E+00 | -3.4E+00 | -2.52E+00 | 3.175E+01 | -8.176E+01 | 8.758E+01 | -3.189E-01 |
| 3 | -3.669E+11 | -9.85E-02 | -7.823E-01 | 3.099E+00 | -7.382E+00 | -7.639E+00 | 1.251E+01 | 9.901E+01 | -3.485E+01 | -3.521E+02 |
| 4 | -1868 | -5.257E-01 | 3.589E-01 | -4.386E+00 | 7.285E-01 | 1.059E+01 | -1.141E+01 | -9.209E+01 | 3.784E+01 | -3.268E+02 |
| 5 | -9.282E+10 | 3.676E-02 | -1.773E-01 | -3.752E-03 | 8.42E-02 | 9.014E-02 | -1.47E-02 | -1.278E-01 | -1.076E-01 | 1.781E-01 |
| 6 | -1.168 | 1.459E-01 | -2.791E-02 | 2.716E-03 | 1.118E-03 | 2.922E-04 | -2.61E-04 | 0 | 0 | 0 |
| 9 | -1E+07 | 1.325E-01 | -2.063E-01 | 1.3E-01 | -2.509E-02 | -5.353E-03 | 9.766E-04 | 4.486E-04 | 5.168E-05 | -3.817E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
