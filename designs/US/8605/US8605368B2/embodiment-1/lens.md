# Miniature camera lens, 5 elements, 2.89 mm, f/2.45

- lens: US8605368B2/embodiment-1
- source: US8605368B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.45
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.89 mm at f/2.45, with a
half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.09944 | 0.417 | 1.544 / 55.9 | element 1, asphere |
| 3 | -82.3723 | 0.078 | air | asphere |
| 4 | -3.1928 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | -93.8086 | 0.285 | air | asphere |
| 6 | -6.7366 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | -89.1266 | 0.179 | air | asphere |
| 8 | -2.24761 | 0.55 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.72003 | 0.326 | air | asphere |
| 10 | -2.87097 | 0.26 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.17292 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.29714 | 4.74951E-01 | -5.22347E-01 | 7.25655E-01 | -8.64537E-01 | -5.19251E-01 | -3.31404E-01 |
| 3 | -50 | -3.58637E-02 | 2.77005E-02 | -7.23864E-01 | 8.35565E-01 | -3.04364E+00 | 2.22908E+00 |
| 4 | -47.758 | 2.22029E-02 | 1.69071E-01 | 5.8716E-02 | -3.442E+00 | 7.91997E+00 | -4.23425E+00 |
| 5 | -50 | 2.10591E-01 | -9.60221E-02 | 4.85417E-01 | -2.07191E+00 | 2.84703E+00 | 5.61982E-01 |
| 6 | -1 | -4.93498E-01 | -3.57726E-01 | 1.20436E+00 | -2.01455E+00 | 3.66405E-01 | 1.92064E-07 |
| 7 | -1 | -3.25479E-01 | -1.26064E-01 | 4.66071E-01 | -2.50141E-01 | 4.35525E-01 | 1.93913E-07 |
| 8 | 1.83907 | 6.93226E-02 | 1.80204E-01 | -8.04686E-01 | 1.50609E+00 | -1.11814E+00 | 2.46406E-01 |
| 9 | -3.23518 | -1.8132E-01 | 4.34202E-01 | -4.30447E-01 | 3.1717E-01 | -1.24884E-01 | 7.94185E-03 |
| 10 | -39.2286 | -4.7767E-02 | -4.84966E-02 | 4.15799E-02 | -5.18292E-03 | -1.81528E-03 | 3.62972E-04 |
| 11 | -10.8876 | -1.01866E-01 | 4.09869E-02 | -1.98127E-02 | 6.76715E-03 | -1.58712E-03 | 1.79077E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.4 | mm | 0.0912 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
