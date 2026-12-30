# Miniature camera lens, 5 elements, 2.77 mm

- lens: US8456564B2/table-18
- source: US8456564B2
- example: Table 17, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.77 mm.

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
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.868 | 0.35 | 1.487 / 70.45 | element 1, asphere |
| 2 | infinity | 0.444 | 1.589 / 61.113 | element 2, stop |
| 3 | 5 | 0.387 | air | asphere |
| 4 | -4.066 | 1.249 | 1.589 / 61.113 | element 3, asphere |
| 5 | -194.882 | 0.16 | air | asphere |
| 6 | -2.159 | 0.05 | 1.574 / 29 | element 4, asphere |
| 7 | infinity | 0.3 | 1.514 / 66.926 | filter or cover glass |
| 8 | infinity | 0.18 | 1.574 / 29 | element 5 |
| 9 | 6.243 | 0.058 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2543 | -4.666E-02 | -4.372E-01 | 1.882E+00 | -2.935E+00 | -1.091E+01 | 3.148E+01 | -2.501E+01 | 9.604E+00 | 2.944E+00 |
| 3 | 5.892 | 4.011E-02 | -2.151E-01 | 3.239E+00 | -1.171E+01 | 3.209E+00 | 5.492E+01 | 0 | 1.366E+01 | -3.019E+01 |
| 4 | -121.3 | -6.52E-01 | 6.42E-01 | -5.189E+00 | 3.2E+00 | 1.415E+01 | -8.26E+00 | -1.11E+02 | -7.829E+01 | -2.395E+02 |
| 5 | -1E+11 | 8.052E-02 | -1.043E-01 | 4.587E-02 | 2.467E-03 | -7.27E-03 | -1.161E-03 | 1.061E-03 | 1.707E-04 | -8.488E-05 |
| 6 | -1.27 | 1.413E-01 | -2.039E-02 | -2.146E-03 | 1.936E-04 | 3.325E-04 | -4.6E-05 | 0 | 0 | 0 |
| 9 | -1E+07 | 2.237E-01 | -3.293E-01 | 1.519E-01 | -1.753E-02 | -4.949E-03 | 5.386E-04 | 2.683E-04 | 2.957E-05 | -1.897E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
