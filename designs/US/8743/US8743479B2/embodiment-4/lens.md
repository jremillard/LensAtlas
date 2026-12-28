# Miniature camera lens, 5 elements, 3.18 mm, f/2.2

- lens: US8743479B2/embodiment-4
- source: US8743479B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.18
- f_number: 2.2
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.18 mm at f/2.2, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41957 | 0.513 | 1.569 / 71.3 | element 1, asphere |
| 2 | 3.381 | 0.088 | air | asphere |
| 3 | infinity | 0.094 | air | stop |
| 4 | 1.76412 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.32518 | 0.137 | air | asphere |
| 6 | 14.9896 | 0.494 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.82814 | 0.347 | air | asphere |
| 8 | -1.06545 | 0.305 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.98245 | 0.043 | air | asphere |
| 10 | -45.4545 | 0.749 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.37445 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0628349 | 3.06196E-03 | 5.83453E-02 | -9.95031E-02 | 2.68971E-01 | -2.50266E-01 | 1.28587E-01 | 0 |
| 2 | -20 | -7.51857E-02 | 1.32631E-01 | 3.74908E-01 | -1.49287E+00 | 2.22463E+00 | -1.35362E+00 | 0 |
| 4 | -3.93736 | -4.59255E-01 | 1.13264E-01 | -3.32304E-01 | 5.98379E-01 | -1.2964E-01 | -2.03336E+00 | 0 |
| 5 | -0.979654 | -3.49822E-01 | -5.10889E-02 | 4.93364E-01 | -4.94095E-01 | -1.19399E+00 | 9.97571E-01 | 0 |
| 6 | -3.35126 | 8.65503E-02 | -4.42813E-02 | 4.24904E-01 | 5.58771E-02 | -1.75993E+00 | 2.41496E+00 | -1.02108E+00 |
| 7 | 0.868361 | 3.65375E-02 | -6.85988E-02 | 3.94719E-02 | 4.38203E-01 | -6.02879E-01 | 7.98787E-01 | 0 |
| 8 | -1.15297 | 4.09897E-01 | -8.14522E-01 | 4.8615E-01 | -2.10638E-01 | 4.76362E-01 | -7.75542E-01 | 2.16157E-01 |
| 9 | -0.648291 | 4.68642E-01 | -5.38333E-01 | 2.2476E-01 | 1.74374E-01 | -8.60945E-02 | -1.11467E-01 | 6.39583E-02 |
| 10 | -1 | -2.92986E-01 | 5.04462E-02 | 6.65874E-04 | 3.24633E-02 | -1.29266E-02 | -1.7191E-02 | 1.16598E-02 |
| 11 | -11.3906 | -1.31707E-01 | 7.12963E-02 | -4.04165E-02 | 1.40593E-02 | -2.99235E-03 | 2.78757E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.46 | mm | 0.0837 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.1 | mm | 0.0648 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
