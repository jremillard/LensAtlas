# Miniature camera lens, 6 elements, 4.165 mm, f/2

- lens: US10551594B2/embodiment-1
- source: US10551594B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.165
- f_number: 2
- half_field_deg: 40.14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.165 mm at f/2, with a half field of 40.14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.292 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.84 | 0.371 | 1.6791 / 56.3 | element 1, asphere |
| 2 | 2.253 | 0.173 | air | asphere |
| 3 | 2.549 | 0.427 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.594 | 0.343 | air | asphere |
| 5 | 282.34 | 0.218 | 1.7293 / 20.5 | element 3, asphere |
| 6 | 282.248 | 0.252 | air | asphere |
| 7 | -2.82 | 0.527 | 1.7001 / 57.21 | element 4, asphere |
| 8 | -1.514 | 0.054 | air | asphere |
| 9 | -1.725 | 0.246 | 1.614 / 25.6 | element 5, asphere |
| 10 | -9.375 | 0.223 | air | asphere |
| 11 | 1.606 | 1.058 | 1.5015 / 38.39 | element 6, asphere |
| 12 | 1.877 | 0.704 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7047E-01 | -0.016471442 | 0.00728881 | -0.011796018 | 0.012941522 | -0.010074209 | 0.003081325 | -0.000357796 |
| 2 | 2.3638E-01 | -0.031006922 | -0.001842867 | 0.007230357 | -0.002649362 | -0.013968306 | 0.007964928 | -0.001529179 |
| 3 | -7.2460E+00 | 0.003724244 | -0.043462758 | 0.003453493 | 0.035522641 | -0.07346145 | 0.032779637 | -0.002655984 |
| 4 | 1.1560E+01 | -0.050592522 | -0.034780226 | -0.037676256 | 0.059149079 | -0.067448323 | 0.027661419 | -0.001365027 |
| 5 | -1.6583E+05 | -0.082160918 | -0.038701081 | -0.063030232 | -0.008141922 | 0.027972529 | 0.003870432 | -0.002045385 |
| 6 | 3.7506E+04 | -0.052311871 | 0.038330167 | -0.14116746 | 0.15286997 | -0.087043087 | 0.021048724 | -7.69773E-05 |
| 7 | 3.2064E+00 | -0.044884782 | 0.055972554 | 0.077571934 | -0.056248069 | -0.012117905 | 0.020429892 | -0.004513464 |
| 8 | -3.2798E-01 | 0.013053393 | -0.035117881 | 0.061538955 | -0.036875821 | 0.017947332 | -0.002980526 | -7.37826E-05 |
| 9 | -8.8724E+00 | 0.017537761 | -0.20092155 | 0.36185248 | -0.43049886 | 0.30193681 | -0.11163354 | 0.016787003 |
| 10 | -8.5430E-01 | -0.1641236 | 0.23673514 | -0.25760283 | 0.17142179 | -0.063713951 | 1.24E-02 | -9.90E-04 |
| 11 | -1.1751E+01 | -0.1641236 | 0.031249738 | -0.002283517 | -0.000273392 | 1.43E-05 | 7.67E-06 | -7.16E-07 |
| 12 | -4.1701E+00 | -0.10563077 | 0.016468626 | -0.002975045 | 0.000318783 | -1.76E-05 | 4.09E-07 | -4.55E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.165 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-0.1641236),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.
