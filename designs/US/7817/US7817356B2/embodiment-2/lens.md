# Miniature camera lens, 4 elements, 4.608 mm, f/2.8

- lens: US7817356B2/embodiment-2
- source: US7817356B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.608
- f_number: 2.8
- half_field_deg: 32.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SEIKO Precision Inc. from the patent "Imaging lens, and imaging apparatus
and mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.608 mm at f/2.8, with a half field of 32.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.416 | 0.908 | 1.53116 / 56 | 2 in the patent, element 1, asphere |
| 2 | -3.359 | 0.1 | air | 3 in the patent, asphere |
| 3 | -14.406 | 0.4 | 1.58547 / 30 | 4 in the patent, element 2, asphere |
| 4 | 2.444 | 0.862 | air | 5 in the patent, asphere |
| 5 | -5.781 | 1.155 | 1.53116 / 56 | 6 in the patent, element 3, asphere |
| 6 | -1.357 | 0.154 | air | 7 in the patent, asphere |
| 7 | 1.556 | 0.4 | 1.53116 / 30 | 8 in the patent, element 4, asphere |
| 8 | 0.781 | 0.65 | air | 9 in the patent, asphere |
| 9 | infinity | 0.35 | 1.5168 / 64 | 10 in the patent |
| 10 | infinity | 0.92 | air | 11 in the patent |
| 11 | infinity | 0.000957 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.682206496 | -1.627847E-03 | -9.741218E-03 | -3.2307182E-02 | 3.2152198E-02 | -2.89326E-02 |
| 2 | 4.757370151 | -3.3646083E-02 | -1.9618745E-02 | 4.921846E-03 | 5.26094E-04 | -4.463948E-03 |
| 3 | 0 | -8.6578993E-02 | 6.468577E-03 | 2.1496861E-02 | -1.1107713E-02 | 5.771619E-03 |
| 4 | -2.569976541 | -2.0735684E-02 | 2.3323707E-02 | 7.50926E-04 | -1.260885E-03 | 5.12636E-04 |
| 5 | 0 | 1.980879E-02 | -2.5761187E-02 | 3.654112E-03 | 2.072957E-03 | -7.06273E-04 |
| 6 | -0.488011208 | 1.17400853E-01 | -5.5833701E-02 | 1.8857554E-02 | -2.975043E-03 | 3.32599E-04 |
| 7 | -9.602261993 | -7.0776493E-02 | -3.651571E-03 | 4.563243E-03 | -5.19578E-04 | -1.17693E-05 |
| 8 | -3.325766149 | -7.8686195E-02 | 2.0520578E-02 | -4.194509E-03 | 4.9494E-04 | -2.6369E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.608 | mm | 0.0184 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
