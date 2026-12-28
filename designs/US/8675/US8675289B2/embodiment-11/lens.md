# Miniature camera lens, 5 elements, 2.69 mm, f/2.2

- lens: US8675289B2/embodiment-11
- source: US8675289B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2.2
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.69 mm at f/2.2, with a
half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.084 | air | stop |
| 2 | 1.49175 | 0.534 | 1.53 / 55.8 | element 1, asphere |
| 3 | -45.7322 | 0.269 | air | asphere |
| 4 | -5.5258 | 0.22 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.1957 | 0.051 | air | asphere |
| 6 | 5.6216 | 0.546 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.98878 | 0.272 | air | asphere |
| 8 | -0.674 | 0.31 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.80486 | 0.053 | air | asphere |
| 10 | -22.9885 | 0.795 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.49145 | 0.35 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36106 | -4.43661E-02 | 4.27146E-02 | -1.21829E-01 | 8.26566E-02 | -1.10184E+00 | 8.55185E-02 | 0 |
| 3 | 20 | -1.15179E-01 | -3.26615E-01 | 6.27819E-01 | -1.16115E+00 | -3.28612E-02 | -1.22676E-01 | 0 |
| 4 | 4.89019 | -6.15468E-01 | 9.01991E-01 | -1.07892E+00 | 1.59134E-01 | -1.0465E-01 | 7.84949E-02 | 0 |
| 5 | -37.785 | -3.3327E-01 | 4.28779E-01 | -4.2524E-01 | -6.1036E-03 | -6.54936E-02 | 4.88201E-02 | 0 |
| 6 | 20 | -6.9144E-02 | -2.32924E-01 | 4.81925E-01 | -2.33129E-01 | -1.68997E+00 | 2.96101E+00 | -1.7716E+00 |
| 7 | -0.115418 | 1.61626E-01 | -3.55035E-03 | 7.39E-03 | 6.567E-01 | -4.95949E-01 | -8.97857E-03 | 0 |
| 8 | -0.817305 | 4.1509E-02 | -2.36569E-01 | 1.24919E+00 | -1.34638E+00 | 5.04166E-01 | 3.95601E-01 | -4.21114E-01 |
| 9 | -0.537748 | 5.65227E-02 | 7.11105E-02 | 8.04424E-02 | 9.27795E-02 | -6.4795E-02 | -4.45212E-02 | 5.20915E-02 |
| 10 | -20 | -2.39529E-01 | 1.0374E-01 | -4.96521E-02 | 1.21381E-02 | 5.31833E-03 | -4.75049E-04 | -6.22991E-04 |
| 11 | -5.37873 | -9.54901E-02 | 4.41261E-02 | -2.07573E-02 | 5.93182E-03 | -9.41511E-04 | 6.12254E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.74 | mm | 0.0219 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -68.43 | mm | 0.547 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
