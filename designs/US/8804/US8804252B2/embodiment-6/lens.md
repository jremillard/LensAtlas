# Miniature camera lens, 4 elements, 1.48 mm, f/1.65

- lens: US8804252B2/embodiment-6
- source: US8804252B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 1.65
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.48 mm at f/1.65, with a
half field of 18.8 degrees.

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
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 0.73598 | 0.39 | 1.603 / 38 | element 1, asphere |
| 3 | 2.73522 | 0.053 | air | asphere |
| 4 | 1.08457 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 0.56436 | 0.138 | air | asphere |
| 6 | 31.1544 | 0.351 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.45441 | 0.03 | air | asphere |
| 8 | -4.7244 | 0.25 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.71251 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.04809 | 7.40231E-01 | 4.7416E-01 | -1.16031E-01 | 8.62705E+00 | 0 | 0 | 0 |
| 3 | -63.5545 | -6.51617E-01 | -1.3783E+00 | 3.00943E+01 | -1.15877E+02 | 0 | 0 | 0 |
| 4 | -20 | -1.15056E+00 | -2.76483E+01 | 2.27942E+02 | -9.32328E+02 | 1.5913E+03 | 0 | 0 |
| 5 | 0.174648 | -2.18405E+00 | -2.21203E+01 | 1.21558E+02 | -5.03908E+02 | 1.05641E+03 | 0 | 0 |
| 6 | -37.8418 | 1.50514E+00 | -1.02063E+01 | 5.52965E+01 | -6.80588E+02 | 2.75735E+03 | 5.25313E+03 | -4.12731E+04 |
| 7 | -5.58995 | -2.03365E+00 | 2.54784E+01 | -1.41181E+02 | 2.37333E+02 | 3.04787E+03 | -5.56996E+03 | -2.41286E+04 |
| 8 | -90 | -9.9623E-01 | -3.25348E+00 | 3.28722E+01 | 8.1732E+01 | -1.76714E+03 | 1.21271E+04 | -3.16383E+04 |
| 9 | 0.328192 | -5.50619E+00 | 2.18542E+01 | -8.0825E+01 | 1.16797E+02 | 2.16402E+02 | -1.08771E+03 | 9.16376E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.84 | mm | 0.00672 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.14 | mm | 0.00912 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
