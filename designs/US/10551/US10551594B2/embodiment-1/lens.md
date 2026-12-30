# Miniature camera lens, 6 elements, 4.165 mm, f/2

- lens: US10551594B2/embodiment-1
- source: US10551594B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.165
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.165 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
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
| 1 | 0.47047 | -1.6471442E-02 | 7.28881E-03 | -1.1796018E-02 | 1.2941522E-02 | -1.0074209E-02 | 3.081325E-03 | -3.57796E-04 |
| 2 | 0.23638 | -3.1006922E-02 | -1.842867E-03 | 7.230357E-03 | -2.649362E-03 | -1.3968306E-02 | 7.964928E-03 | -1.529179E-03 |
| 3 | -7.246 | 3.724244E-03 | -4.3462758E-02 | 3.453493E-03 | 3.5522641E-02 | -7.346145E-02 | 3.2779637E-02 | -2.655984E-03 |
| 4 | 11.56 | -5.0592522E-02 | -3.4780226E-02 | -3.7676256E-02 | 5.9149079E-02 | -6.7448323E-02 | 2.7661419E-02 | -1.365027E-03 |
| 5 | -165830 | -8.2160918E-02 | -3.8701081E-02 | -6.3030232E-02 | -8.141922E-03 | 2.7972529E-02 | 3.870432E-03 | -2.045385E-03 |
| 6 | 37506 | -5.2311871E-02 | 3.8330167E-02 | -1.4116746E-01 | 1.5286997E-01 | -8.7043087E-02 | 2.1048724E-02 | -7.69773E-05 |
| 7 | 3.2064 | -4.4884782E-02 | 5.5972554E-02 | 7.7571934E-02 | -5.6248069E-02 | -1.2117905E-02 | 2.0429892E-02 | -4.513464E-03 |
| 8 | -0.32798 | 1.3053393E-02 | -3.5117881E-02 | 6.1538955E-02 | -3.6875821E-02 | 1.7947332E-02 | -2.980526E-03 | -7.37826E-05 |
| 9 | -8.8724 | 1.7537761E-02 | -2.0092155E-01 | 3.6185248E-01 | -4.3049886E-01 | 3.0193681E-01 | -1.1163354E-01 | 1.6787003E-02 |
| 10 | -0.8543 | -1.641236E-01 | 2.3673514E-01 | -2.5760283E-01 | 1.7142179E-01 | -6.3713951E-02 | 1.24E-02 | 0 |
| 11 | -11.751 | -1.641236E-01 | 3.1249738E-02 | -2.283517E-03 | -2.73392E-04 | 0 | 0 | 0 |
| 12 | -4.1701 | -1.0563077E-01 | 1.6468626E-02 | -2.975045E-03 | 3.18783E-04 | 0 | 0 | 0 |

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
- The F-number is the one the patent names for the invention as a whole, not next to the table.
