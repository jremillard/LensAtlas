# Miniature camera lens, 6 elements, 3.46 mm, f/2.3

- lens: US9013807B1/embodiment-8
- source: US9013807B1
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 2.3
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.46 mm at f/2.3, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.049 | air | stop |
| 2 | 4.004 | 0.569 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.617 | 0.096 | air | asphere |
| 4 | -19.41 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.363 | 0.379 | air | asphere |
| 6 | 5.527 | 0.485 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.136 | 0.489 | air | asphere |
| 8 | -4.586 | 0.727 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.914 | 0.12 | air | asphere |
| 10 | -47.281 | 0.28 | 1.64 / 23.3 | element 5, asphere |
| 11 | 5.655 | 0.1 | air | asphere |
| 12 | 1.656 | 0.28 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.742 | 0.75 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.984 | -3.8429E-02 | -5.4201E-02 | -2.1477E-02 | -8.0445E-03 | -1.7397E-02 | -1.3204E-02 |
| 3 | -11.901 | -7.5363E-02 | -8.0226E-02 | 3.5584E-02 | -1.1711E-02 | -1.9402E-02 | 2.7715E-03 |
| 4 | -20 | 1.8385E-02 | -2.7817E-02 | 2.127E-02 | -2.1348E-02 | 2.126E-02 | -6.7191E-03 |
| 5 | -31.086 | 3.0579E-02 | -3.8022E-03 | 7.2656E-03 | -2.2604E-02 | 1.6746E-02 | -3.4339E-03 |
| 6 | -17.247 | -1.0415E-01 | 9.7417E-03 | 2.1687E-02 | -1.5092E-02 | 4.3605E-03 | 0 |
| 7 | -8.2791 | -7.6144E-02 | -1.8714E-02 | 8.5844E-03 | -3.823E-03 | 4.6664E-05 | 0 |
| 8 | -7.71 | 4.9691E-03 | -6.544E-03 | -2.0837E-02 | 1.4157E-02 | -4.6125E-03 | 4.9493E-04 |
| 9 | -3.3035 | -3.8915E-02 | 9.2719E-03 | -1.0185E-03 | -3.4991E-04 | 3.5452E-04 | 0 |
| 10 | -20 | 2.215E-02 | -1.1249E-02 | 2.5391E-06 | -2.3472E-04 | 3.7683E-05 | 0 |
| 11 | 1.2658 | -1.9673E-02 | 1.3919E-02 | -1.1168E-02 | 3.1884E-03 | -4.4142E-04 | 2.6692E-05 |
| 12 | -1 | -1.3795E-01 | 1.5666E-02 | 1.2849E-03 | -2.851E-04 | -9.6234E-06 | 2.6615E-06 |
| 13 | -3.1045 | -6.1241E-02 | 1.0719E-02 | -1.0586E-03 | 4.6111E-05 | 2.0002E-06 | -4.2111E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
