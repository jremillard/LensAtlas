# Miniature camera lens, 6 elements, 4.11 mm, f/2.17

- lens: US9448385B2/embodiment-8
- source: US9448385B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.17
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.11 mm at f/2.17, with a half field
of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.32 | air | stop |
| 2 | 1.479 | 0.568 | 1.544 / 55.9 | element 1, asphere |
| 3 | -155.451 | 0.05 | air | asphere |
| 4 | -5.732 | 0.23 | 1.583 / 30.2 | element 2, asphere |
| 5 | 7.331 | 0.415 | air | asphere |
| 6 | 7.832 | 0.31 | 1.608 / 25.7 | element 3, asphere |
| 7 | 4.672 | 0.262 | air | asphere |
| 8 | -3.306 | 0.506 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.687 | 0.254 | air | asphere |
| 10 | 3.544 | 0.336 | 1.64 / 23.3 | element 5, asphere |
| 11 | 3.132 | 0.711 | air | asphere |
| 12 | -76.923 | 0.38 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.494 | 0.3 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15957 | -1.2492E-02 | 7.5892E-02 | -2.3788E-01 | 3.255E-01 | -1.9389E-01 | 0 | 0 |
| 3 | -70 | -5.3893E-02 | -1.1668E-01 | 6.8155E-01 | -1.1202E+00 | 8.044E-01 | -2.3146E-01 | 0 |
| 4 | -43.029 | -4.7189E-02 | -1.3121E-02 | 7.378E-01 | -1.4996E+00 | 1.2893E+00 | -3.814E-01 | 0 |
| 5 | 18.994 | 1.8209E-02 | 6.3942E-02 | 1.8843E-01 | -4.6378E-01 | 3.5743E-01 | 7.8604E-04 | 0 |
| 6 | -50 | -3.0714E-01 | 5.1234E-01 | -2.5718E+00 | 6.827E+00 | -1.0414E+01 | 8.2898E+00 | -2.6002E+00 |
| 7 | -6.0758 | -1.8751E-01 | 2.3529E-01 | -8.6512E-01 | 1.6704E+00 | -1.8399E+00 | 1.0625E+00 | -2.3565E-01 |
| 8 | -22.371 | 1.6088E-02 | 8.2061E-02 | -1.0619E-01 | 4.7866E-02 | -7.3709E-03 | 0 | 0 |
| 9 | -1.4883 | 2.5735E-02 | -6.4806E-03 | 4.7927E-03 | 5.5093E-02 | -5.4965E-02 | 1.8923E-02 | -2.2967E-03 |
| 10 | -7.2875 | -1.1653E-01 | 4.1369E-02 | -3.2604E-02 | 7.3755E-03 | -3.8128E-04 | 0 | 0 |
| 11 | -30.481 | -6.5131E-02 | -4.4224E-03 | 9.0529E-03 | -1.0087E-02 | 4.5557E-03 | -8.7141E-04 | 6.2085E-05 |
| 12 | 1 | -3.057E-01 | 1.6628E-01 | -5.738E-02 | 1.5218E-02 | -2.7788E-03 | 2.9685E-04 | -1.4076E-05 |
| 13 | -12.807 | -1.7512E-01 | 9.4642E-02 | -4.0636E-02 | 1.2564E-02 | -2.467E-03 | 2.6627E-04 | -1.188E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.78 | mm | 0.158 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.71 | mm | 0.0457 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -61.7 | mm | 0.494 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
