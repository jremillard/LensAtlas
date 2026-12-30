# Miniature camera lens, 6 elements, 4.531 mm, f/2.2

- lens: US10451844B2/embodiment-3
- source: US10451844B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.531
- f_number: 2.2
- half_field_deg: 40.715
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.531 mm at f/2.2, with a half field of
40.715 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.909 | 0.676 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.269 | 0.075 | air | asphere |
| 3 | 5.638 | 0.275 | 2.1021 / 16.77 | element 2, asphere |
| 4 | 3.588 | 0.315 | air | asphere |
| 5 | -32.567 | 0.544 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.123 | 0.282 | air | asphere |
| 7 | -5.416 | 0.173 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -6.068 | 0.388 | air | asphere |
| 9 | 2.879 | 0.43 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -28.876 | 0.802 | air | asphere |
| 11 | -1.389 | 0.203 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -8.579 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1138 | 1.6083E-02 | -1.0862E-02 | -2.8982E-03 | 1.37E-02 | -5.9325E-03 | 5.5515E-03 | -2.6578E-03 |
| 2 | 19.714 | -1.4376E-01 | 1.2892E-01 | -2.3718E-02 | -2.5354E-02 | 1.9195E-02 | 1.5821E-02 | 9.7214E-04 |
| 3 | 22.636 | -1.4494E-01 | 1.5832E-01 | -5.8916E-02 | -1.954E-02 | 1.3121E-02 | 1.2773E-02 | -5.4046E-03 |
| 4 | 4.5498 | -6.5175E-02 | 9.3359E-02 | -2.6635E-02 | 8.6117E-03 | -4.3761E-02 | 3.8581E-02 | -7.7379E-03 |
| 5 | 0 | -6.482E-02 | -2.2943E-03 | -2.3419E-03 | -1.4667E-02 | 2.3952E-02 | -2.414E-02 | 1.4684E-02 |
| 6 | 1.8402 | -7.3107E-02 | -1.3576E-02 | 2.1203E-03 | 1.0142E-03 | -1.388E-02 | 9.6024E-03 | -2.1776E-03 |
| 7 | -62.476 | -1.2354E-01 | 7.0558E-02 | -1.4038E-02 | -1.0304E-04 | 2.5149E-03 | -1.2693E-03 | 1.6704E-04 |
| 8 | -1.7359 | -1.2257E-01 | 6.0743E-02 | -8.7636E-04 | -2.1219E-03 | -3.3004E-04 | 1.1527E-04 | 3.6666E-06 |
| 9 | -0.97644 | -5.9921E-02 | -8.5184E-04 | -5.1573E-04 | -9.4814E-04 | 5.8201E-04 | -1.9138E-04 | 2.3782E-05 |
| 10 | -4959.1 | 3.3097E-02 | -3.191E-02 | 9.0205E-03 | -1.5428E-03 | 1.7978E-04 | -1.5646E-05 | 8.5657E-07 |
| 11 | -1.6641 | 2.1766E-02 | -1.572E-02 | 5.8187E-03 | -9.8922E-04 | 9.007E-05 | -4.1251E-06 | 1.0957E-07 |
| 12 | -201.35 | 5.7594E-03 | -8.3594E-03 | 2.6444E-03 | -5.1175E-04 | 5.2779E-05 | -2.6511E-06 | 5.9615E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.531 | mm | 0.0181 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
