# Miniature camera lens, 6 elements, 2.79 mm, f/2.45

- lens: US8643957B2/embodiment-1
- source: US8643957B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.45
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 2.79 mm at f/2.45, with a half field of 45
degrees.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 1.995 | 0.325 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.426 | 0.092 | air | asphere |
| 4 | 1.87 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.605 | 0.162 | air | asphere |
| 6 | 2.913 | 0.535 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.622 | 0.244 | air | asphere |
| 8 | -0.596 | 0.24 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.036 | 0.05 | air | asphere |
| 10 | 4.902 | 0.61 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.029 | 0.05 | air | asphere |
| 12 | 1.677 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.655 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.529 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.62064 | -2.9608E-03 | 3.7665E-02 | -4.5767E-02 | -4.9839E-01 | 2.0282E+00 | -3.6199E+00 |
| 3 | -9.9561 | -1.8309E-01 | 4.5425E-01 | -7.7023E-01 | -7.9717E-01 | 6.6948E-01 | -3.4242E-01 |
| 4 | -6.5676 | -3.2911E-01 | 5.9504E-01 | -8.9569E-01 | -2.7979E-01 | 1.4441E-02 | -1.9141E+00 |
| 5 | -8.0737 | -1.7576E-01 | 3.0653E-01 | -4.2416E-01 | 1.5299E-03 | -2.9656E-01 | 1.2347E-01 |
| 6 | -1.3337 | -1.4804E-01 | -2.1157E-02 | 7.5048E-02 | -1.4045E-01 | -1.6712E-01 | 2.1664E-02 |
| 7 | -22.546 | -3.2845E-02 | -1.7725E-01 | 3.6802E-02 | -1.0044E-02 | -1.1397E-02 | 2.6843E-02 |
| 8 | -2.1428 | 3.814E-01 | -8.552E-01 | 1.1576E+00 | -9.1411E-01 | 5.9578E-01 | -2.2679E-01 |
| 9 | -3.2913 | 1.5773E-01 | -2.6508E-01 | 3.3332E-01 | -2.3855E-01 | 1.33E-01 | -3.6577E-02 |
| 10 | -0.22625 | -1.7199E-01 | 1.8244E-01 | -9.1689E-02 | 1.2349E-02 | 6.7585E-04 | 5.7344E-05 |
| 11 | -6.4754 | -3.4326E-02 | 5.486E-03 | 1.0442E-01 | -8.6537E-02 | 2.5923E-02 | -2.7594E-03 |
| 12 | -10.636 | -1.1205E-01 | 3.2206E-02 | -5.7945E-03 | 4.1627E-04 | 1.2805E-04 | -2.0075E-05 |
| 13 | -4.3436 | -8.8015E-02 | 2.8413E-02 | -6.9472E-03 | 1.007E-03 | -1.352E-04 | 1.178E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
