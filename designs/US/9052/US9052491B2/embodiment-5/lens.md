# Miniature camera lens, 5 elements, 3.81 mm, f/1.85

- lens: US9052491B2/embodiment-5
- source: US9052491B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 1.85
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/1.85, with a half field of
37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.427 | air | stop |
| 2 | 1.33 | 0.671 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.757 | 0.035 | air | asphere |
| 4 | 9.951 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.64 | 0.396 | air | asphere |
| 6 | -12.181 | 0.412 | 1.64 / 23.3 | element 3, asphere |
| 7 | -10.204 | 0.436 | air | asphere |
| 8 | -3.335 | 0.279 | 1.64 / 23.3 | element 4, asphere |
| 9 | -4.364 | 0.05 | air | asphere |
| 10 | 2.118 | 0.942 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.625 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11416 | -1.0979E-02 | 9.7823E-02 | -2.4707E-01 | 3.1149E-01 | -1.7129E-01 | 0 | 0 |
| 3 | -58.953 | -2.2292E-01 | 2.439E-01 | 2.3006E-01 | -8.1408E-01 | 6.7843E-01 | -1.9755E-01 | 0 |
| 4 | -9.7797 | -2.7402E-01 | 5.3913E-01 | -2.2238E-01 | -2.7768E-01 | 3.2828E-01 | -4.9743E-02 | 0 |
| 5 | 5.3714 | -4.6631E-02 | 4.1085E-01 | -9.4177E-01 | 2.444E+00 | -3.5046E+00 | 2.183E+00 | 0 |
| 6 | 49.961 | -9.9642E-02 | -1.7866E-01 | -1.8505E-01 | 2.2319E+00 | -5.3944E+00 | 5.5891E+00 | -2.1932E+00 |
| 7 | -50 | -2.9254E-02 | -2.7109E-01 | 3.1653E-01 | -9.6114E-02 | -1.3844E-01 | 1.5024E-01 | -3.955E-02 |
| 8 | -35.3 | 4.4471E-01 | -7.1216E-01 | 4.9087E-01 | -1.4305E-01 | -5.9019E-02 | 5.1749E-02 | -9.3977E-03 |
| 9 | -0.80309 | 3.8249E-01 | -4.8748E-01 | 3.3457E-01 | -1.5823E-01 | 4.8308E-02 | -8.0959E-03 | 5.4659E-04 |
| 10 | -0.99492 | -2.9245E-01 | 1.2653E-01 | -2.4314E-02 | 1.0199E-03 | 3.9274E-04 | -6.2736E-05 | 2.6935E-06 |
| 11 | -6.0121 | -9.7686E-02 | 4.1954E-02 | -1.6855E-02 | 4.5323E-03 | -7.4884E-04 | 6.8996E-05 | -2.662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 90.86 | mm | 0.727 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.73 | mm | 0.198 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -39.18 | mm | 0.313 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
