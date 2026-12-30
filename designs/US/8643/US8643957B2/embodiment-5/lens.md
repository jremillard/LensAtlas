# Miniature camera lens, 6 elements, 2.83 mm, f/2.32

- lens: US8643957B2/embodiment-5
- source: US8643957B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.32
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 2.83 mm at f/2.32, with a half field of 43
degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.997 | 0.402 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.184 | 0.082 | air | asphere |
| 3 | infinity | 0.032 | air | stop |
| 4 | 3.671 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.674 | 0.143 | air | asphere |
| 6 | 4.319 | 0.588 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.222 | 0.332 | air | asphere |
| 8 | -0.782 | 0.24 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.531 | 0.05 | air | asphere |
| 10 | 3.2 | 0.924 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.799 | 0.124 | air | asphere |
| 12 | 3.726 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.603 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.5773 | 1.9118E-02 | 2.6043E-01 | -5.7266E-01 | 2.6291E-01 | 9.5445E-01 | -1.181E+00 |
| 2 | -3.154 | -1.1098E-02 | 3.4045E-02 | 4.467E-01 | -1.8677E+00 | 6.6948E-01 | -3.4243E-01 |
| 4 | -1 | -2.8111E-01 | 4.8158E-01 | -1.048E+00 | 2.6168E-01 | 1.4432E-02 | -1.9141E+00 |
| 5 | -1 | -3.3544E-01 | 3.9896E-01 | -3.5568E-01 | -6.6087E-01 | 6.9966E-01 | 1.1117E-01 |
| 6 | -15.363 | -1.5588E-01 | 4.6843E-02 | 4.4076E-02 | -2.4826E-01 | -1.091E-01 | 2.0917E-01 |
| 7 | 2.9818 | -7.9314E-02 | -1.2746E-01 | 1.7528E-02 | -2.4544E-02 | -2.7702E-03 | -2.0349E-02 |
| 8 | -1.2769 | 3.1356E-01 | -9.0072E-01 | 1.1181E+00 | -9.3951E-01 | 5.9864E-01 | -1.7233E-01 |
| 9 | -2.0363 | 1.0821E-01 | -2.8896E-01 | 3.2585E-01 | -2.4273E-01 | 1.3237E-01 | -3.1313E-02 |
| 10 | 0.24292 | -1.645E-01 | 1.5187E-01 | -9.4156E-02 | 1.5424E-02 | 6.1608E-04 | -2.8302E-04 |
| 11 | -5.0816 | -4.0682E-02 | -1.7131E-02 | 1.0176E-01 | -8.6303E-02 | 2.6141E-02 | -2.5048E-03 |
| 12 | -28.514 | -1.4083E-01 | 3.6818E-02 | -6.0922E-03 | 5.654E-04 | 1.8511E-04 | -3.5519E-05 |
| 13 | -4.4447 | -7.2183E-02 | 2.2965E-02 | -6.3101E-03 | 1.1306E-03 | -1.2302E-04 | 5.9751E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
