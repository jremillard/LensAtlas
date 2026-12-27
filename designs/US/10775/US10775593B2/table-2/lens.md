# Miniature camera lens, 5 elements, 3.543 mm

- lens: US10775593B2/table-2
- source: US10775593B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.543
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.543 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.393 | 0.591 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.281 | 0.088 | air | asphere |
| 3 | 56.048 | 0.145 | 1.847 / 23.8 | element 2, asphere |
| 4 | 7.687 | 0.44 | air | asphere |
| 5 | -8.5 | 0.162 | 2.024 / 20.41 | element 3, asphere |
| 6 | -10.017 | 0.271 | air | asphere |
| 7 | -5.209 | 0.927 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.055 | 0.409 | air | asphere |
| 9 | -3.417 | 0.368 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.691 | 0.345 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.028359 | -9.3073E-03 | 7.0339E-02 | -2.0042E-01 | 3.4992E-01 | -3.8483E-01 | 2.5511E-01 | -8.5458E-02 |
| 2 | -49.67 | -5.3259E-05 | -1.5592E-01 | 6.5302E-01 | -1.3708E+00 | 1.6481E+00 | -1.0831E+00 | 2.9039E-01 |
| 3 | 99.262 | 4.4577E-03 | 1.1755E-01 | -2.6995E-02 | -6.1165E-02 | 7.6007E-02 | -1.121E-02 | -1.1773E-02 |
| 4 | 51.118 | 6.9402E-03 | 6.6155E-01 | -3.1896E+00 | 9.8188E+00 | -1.704E+01 | 1.5564E+01 | -5.83E+00 |
| 5 | 89.693 | -1.9974E-01 | 3.2743E-01 | -1.7652E+00 | 5.5268E+00 | -1.0149E+01 | 9.8174E+00 | -3.7779E+00 |
| 6 | 60.475 | -1.4955E-01 | -1.6676E-02 | 1.5042E-01 | -3.8833E-01 | 4.4046E-01 | -1.7824E-01 | 1.604E-02 |
| 7 | 6.0614 | -7.6357E-02 | 7.1409E-02 | -7.4963E-02 | 6.0451E-02 | -2.3894E-02 | 4.3796E-03 | -2.8409E-04 |
| 8 | -0.84423 | 1.4336E-01 | -1.3785E-01 | 1.0556E-01 | -4.3144E-02 | 1.0729E-02 | -1.5337E-03 | 8.6578E-05 |
| 9 | -10.402 | -7.5184E-02 | 2.7208E-02 | -3.2657E-03 | 2.4385E-04 | -5.5453E-05 | 9.4071E-06 | -5.2616E-07 |
| 10 | -10.839 | -5.9307E-02 | 2.3382E-02 | -7.9781E-03 | 1.761E-03 | -2.4027E-04 | 1.8795E-05 | -6.3318E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.543 | mm | 0.0142 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.291 | mm | 0.0263 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.46 | mm | 0.0837 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.919 | mm | 0.463 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.247 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.057 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
