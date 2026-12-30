# Miniature camera lens, 5 elements, 4.3 mm, f/2.1

- lens: US11733489B2/embodiment-3
- source: US11733489B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.1
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 8 aspheric surfaces. The focal length is 4.3 mm at
f/2.1, with a half field of 38.35 degrees.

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
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.207 | 0.455 | 1.53 / 55.6 | element 1, asphere |
| 2 | 1.374 | 1.554 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | 7.467 | 1.683 | 1.53 / 55.6 | element 2, asphere |
| 5 | -2.072 | 0.029 | air | asphere |
| 6 | 8.748 | 1.081 | 1.64 / 22.5 | element 3, asphere |
| 7 | 2.01 | 0.273 | air | asphere |
| 8 | 8.786 | 1.615 | 1.73 / 54.7 | element 4 |
| 9 | -4.518 | 0.11 | air |  |
| 10 | -114.808 | 0.781 | 1.64 / 22.5 | element 5, asphere |
| 11 | 43.978 | 1.251 | air | asphere |
| 12 | infinity | 0.7 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47733 | -1.4453E-03 | -2.5932E-03 | -1.4082E-04 | 6.4989E-05 | 7.928E-06 | -4.3786E-06 | 3.3485E-07 |
| 2 | -0.44302 | 1.4125E-02 | 8.6994E-03 | -9.438E-03 | 2.929E-03 | 1.7388E-03 | -1.3928E-03 | 2.9323E-04 |
| 4 | 10.497 | 9.4637E-03 | -1.4951E-02 | 1.5707E-02 | -1.0482E-02 | 3.7524E-03 | -6.8295E-04 | 4.8273E-05 |
| 5 | -0.57719 | 4.2927E-02 | -2.4226E-02 | 9.4502E-03 | -2.6687E-03 | 3.4672E-04 | 1.1906E-05 | -5.5666E-06 |
| 6 | 15.179 | -1.8467E-02 | -2.1777E-03 | 2.6153E-03 | -1.7587E-03 | 5.3034E-04 | -8.1041E-05 | 5.4968E-06 |
| 7 | -4.44 | -3.5807E-02 | 1.6064E-02 | -5.5898E-03 | 6.2929E-04 | 1.975E-04 | -7.0713E-05 | 6.6981E-06 |
| 10 | -502.71 | -2.6327E-02 | -1.0701E-03 | -5.0863E-04 | 1.1279E-04 | 1.5002E-05 | 2.4131E-06 | -6.3361E-07 |
| 11 | 241.51 | -8.9119E-03 | -1.3679E-03 | 5.9375E-04 | -4.791E-05 | 1.6501E-05 | -3.7389E-06 | 3.0013E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
