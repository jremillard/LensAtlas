# Miniature camera lens, 5 elements, 3.79 mm, f/2.1

- lens: US9001435B2/embodiment-9
- source: US9001435B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.1
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2.1, with a
half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.361 | 0.592 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.289 | 0.018 | air | asphere |
| 3 | infinity | 0.024 | air | stop |
| 4 | 273.101 | 0.232 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.635 | 0.461 | air | asphere |
| 6 | -6.052 | 0.324 | 1.614 / 25.6 | element 3, asphere |
| 7 | -8.653 | 0.405 | air | asphere |
| 8 | -17.458 | 0.37 | 1.64 / 23.3 | element 4, asphere |
| 9 | 70.901 | 0.1 | air | asphere |
| 10 | 1.815 | 0.924 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.5 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.15841 | -3.2509E-02 | 1.4266E-01 | -4.1548E-01 | 5.6813E-01 | -3.2689E-01 | 6.5859E-03 | 0 |
| 2 | 5 | -8.4641E-02 | -1.7047E-01 | 1.2053E+00 | -2.3645E+00 | 1.9735E+00 | -6.2978E-01 | 0 |
| 4 | 5 | -9.8975E-02 | 6.019E-02 | 7.8695E-01 | -1.9279E+00 | 1.8263E+00 | -5.859E-01 | 0 |
| 5 | -22.806 | 2.238E-02 | 1.7348E-01 | -1.2676E-01 | 5.9856E-02 | -6.9743E-02 | 2.7089E-01 | 0 |
| 6 | 4.9999 | -1.7019E-01 | -2.5252E-01 | -1.2182E-01 | 3.1315E+00 | -8.7135E+00 | 1.0096E+01 | -4.1657E+00 |
| 7 | 38.218 | -1.1086E-01 | -8.1046E-02 | -8.2827E-01 | 3.0599E+00 | -4.5466E+00 | 3.2785E+00 | -8.9853E-01 |
| 8 | 4.3738 | 4.089E-01 | -8.3908E-01 | 8.6004E-01 | -6.3077E-01 | 2.6739E-01 | -5.4179E-02 | 3.9467E-03 |
| 9 | -30 | 1.6378E-01 | -2.3056E-01 | 1.3261E-01 | -5.9556E-02 | 2.068E-02 | -4.1446E-03 | 3.3115E-04 |
| 10 | -3.2135 | -3.7203E-01 | 2.5417E-01 | -1.0153E-01 | 2.6075E-02 | -4.1755E-03 | 3.7732E-04 | -1.4701E-05 |
| 11 | -3.8245 | -1.8318E-01 | 1.1141E-01 | -5.4563E-02 | 1.7571E-02 | -3.3634E-03 | 3.421E-04 | -1.4143E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.42 | mm | 0.275 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.86 | mm | 0.175 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 487.54 | mm | 3.9 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 474.171): nearly powerless 5th element (printed
  487.54, calc 474), sensitive to rounded table values.
