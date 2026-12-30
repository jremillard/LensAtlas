# Miniature camera lens, 5 elements, 3.96 mm, f/2.43

- lens: US8736978B2/embodiment-1
- source: US8736978B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.43
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.96 mm at
f/2.43, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.273 | air | stop |
| 2 | 1.321 | 0.446 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.397 | 0.144 | air | asphere |
| 4 | 3.939 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.942 | 0.304 | air | asphere |
| 6 | 55.794 | 0.283 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.336 | 0.387 | air | asphere |
| 8 | -0.841 | 0.286 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.057 | 0.181 | air | asphere |
| 10 | 2.374 | 0.882 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.861 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.514 / 56.8 |  |
| 13 | infinity | 0.683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.059587 | 6.3738E-04 | 4.5131E-02 | -7.8708E-02 | 1.2232E-02 | 1.9541E-01 | -2.3656E-01 | 0 |
| 3 | -19.242 | -9.8286E-02 | 1.2484E-01 | -6.8277E-02 | -4.6821E-02 | 2.0218E-02 | -7.8151E-02 | 4.6279E-03 |
| 4 | -89.903 | -1.6142E-01 | 1.7968E-01 | 1.0007E-01 | -2.0312E-01 | -9.5982E-02 | 1.1966E-01 | 4.1527E-04 |
| 5 | -6.3514 | -1.3546E-01 | 4.1884E-01 | -2.0883E-01 | 1.3324E-01 | -3.3968E-02 | 3.9534E-02 | -3.2409E-04 |
| 6 | -90 | -1.2075E-01 | -1.6166E-01 | 7.5627E-01 | -1.8234E+00 | 2.8174E+00 | -1.9346E+00 | 3.7936E-01 |
| 7 | 1.3289 | -2.5784E-02 | -2.4738E-02 | 2.9502E-02 | 7.9929E-02 | -3.7818E-03 | -2.526E-02 | 0 |
| 8 | -3.4479 | -6.3089E-02 | -1.0293E-02 | 1.5762E-01 | -8.1939E-02 | -1.4961E-02 | 2.9551E-03 | 4.6279E-03 |
| 9 | -0.73393 | 1.1322E-01 | -3.9041E-02 | 3.8501E-02 | 1.8377E-02 | -5.6609E-03 | -5.9511E-03 | 4.1527E-04 |
| 10 | -16.998 | -2.1658E-01 | 1.5828E-01 | -1.2242E-01 | 7.5987E-02 | -2.648E-02 | 4.6451E-03 | -3.2409E-04 |
| 11 | -8.6191 | -9.7257E-02 | 4.7282E-02 | -2.2582E-02 | 7.8497E-03 | -1.7547E-03 | 2.2485E-04 | -1.2251E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
