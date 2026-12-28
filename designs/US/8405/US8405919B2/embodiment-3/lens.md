# Miniature camera lens, 4 elements, 2.76 mm, f/2.55

- lens: US8405919B2/embodiment-3
- source: US8405919B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.55
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.76 mm at f/2.55, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56793 | 0.373 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.5153 | 0.056 | air | asphere |
| 3 | infinity | 0.354 | air | stop |
| 4 | -11.4286 | 0.234 | 1.544 / 55.9 | element 2, asphere |
| 5 | 11.5256 | 0.375 | air | asphere |
| 6 | -2.53282 | 0.607 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.56658 | 0.04 | air | asphere |
| 8 | 1.8482 | 0.308 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.49612 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.763492 | 7.98798E-03 | -7.55745E-02 | 1.05777E-01 | -3.58552E-01 | -5.77891E-02 | 0 |
| 2 | -1.46434 | -7.59297E-02 | -1.26615E-01 | -2.20569E-01 | 4.32973E-01 | -7.48725E-01 | 0 |
| 4 | -30 | -3.86819E-01 | -1.35412E-01 | -2.73986E-01 | -4.50391E-01 | 8.36949E-01 | 1.29286E+00 |
| 5 | 5 | -2.33277E-01 | -1.02237E-01 | -4.53402E-02 | -1.38267E-01 | -1.49347E-01 | 6.8175E-01 |
| 6 | -3.80194 | 8.26389E-02 | -1.16087E-01 | 1.20089E-01 | -2.21386E-01 | 7.17039E-02 | -6.45809E-03 |
| 7 | -4.03643 | -2.31093E-01 | 1.49539E-01 | 7.36144E-02 | -7.91198E-02 | 1.38314E-02 | 7.11293E-05 |
| 8 | -5.18599 | -2.44111E-01 | 1.13701E-01 | -1.80531E-02 | -2.09897E-03 | 1.37244E-03 | -2.67698E-04 |
| 9 | -4.71487 | -1.50243E-01 | 7.0228E-02 | -2.69466E-02 | 5.50466E-03 | -2.5708E-04 | -5.75418E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.51 | mm | 0.0841 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
