# Miniature camera lens, 5 elements, 3.545 mm, f/1.7

- lens: US10775593B2/table-2
- source: US10775593B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.545
- f_number: 1.7
- half_field_deg: 41.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.545 mm at
f/1.7, with a half field of 41.84 degrees.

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
- Half field: 41.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.404 | air | stop in the patent, stop |
| 2 | 1.393 | 0.591 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 5.281 | 0.088 | air | 2 in the patent, asphere |
| 4 | 56.048 | 0.145 | 1.847 / 23.8 | 3 in the patent, element 2, asphere |
| 5 | 7.687 | 0.44 | air | 4 in the patent, asphere |
| 6 | -8.5 | 0.162 | 2.024 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -10.017 | 0.271 | air | 6 in the patent, asphere |
| 8 | -5.209 | 0.927 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -1.055 | 0.409 | air | 8 in the patent, asphere |
| 10 | -3.417 | 0.368 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.691 | 0.345 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.527 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.028359 | -9.3073E-03 | 7.0339E-02 | -2.0042E-01 | 3.4992E-01 | -3.8483E-01 | 2.5511E-01 | -8.5458E-02 |
| 3 | -49.67 | -5.3259E-05 | -1.5592E-01 | 6.5302E-01 | -1.3708E+00 | 1.6481E+00 | -1.0831E+00 | 2.9039E-01 |
| 4 | 99.262 | 4.4577E-03 | 1.1755E-01 | -2.6995E-02 | -6.1165E-02 | 7.6007E-02 | -1.121E-02 | -1.1773E-02 |
| 5 | 51.118 | 6.9402E-03 | 6.6155E-01 | -3.1896E+00 | 9.8188E+00 | -1.704E+01 | 1.5564E+01 | -5.83E+00 |
| 6 | 89.693 | -1.9974E-01 | 3.2743E-01 | -1.7652E+00 | 5.5268E+00 | -1.0149E+01 | 9.8174E+00 | -3.7779E+00 |
| 7 | 60.475 | -1.4955E-01 | -1.6676E-02 | 1.5042E-01 | -3.8833E-01 | 4.4046E-01 | -1.7824E-01 | 1.604E-02 |
| 8 | 6.0614 | -7.6357E-02 | 7.1409E-02 | -7.4963E-02 | 6.0451E-02 | -2.3894E-02 | 4.3796E-03 | -2.8409E-04 |
| 9 | -0.84423 | 1.4336E-01 | -1.3785E-01 | 1.0556E-01 | -4.3144E-02 | 1.0729E-02 | -1.5337E-03 | 8.6578E-05 |
| 10 | -10.402 | -7.5184E-02 | 2.7208E-02 | -3.2657E-03 | 2.4385E-04 | -5.5453E-05 | 9.4071E-06 | -5.2616E-07 |
| 11 | -10.839 | -5.9307E-02 | 2.3382E-02 | -7.9781E-03 | 1.761E-03 | -2.4027E-04 | 1.8795E-05 | -6.3318E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.545 | mm | 0.0142 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.453 | mm | 0.0836 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.424 | mm | 0.459 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.246 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.055 | mm | 0.0164 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.84 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal lengths of the elements, focal length, number of surfaces.
- **Doubtful value** `f_element3` (calculated -57.9419): printed Table 1 value differs by under 1%
  from what the rounded radii and indices of Table 2 give.
