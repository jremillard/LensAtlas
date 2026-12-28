# Miniature camera lens, 5 elements, 5.48 mm, f/2.8

- lens: US9581789B2/embodiment-4
- source: US9581789B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- f_number: 2.8
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.48 mm at f/2.8, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.387 | 0.774 | 1.544 / 55.9 | element 1, asphere |
| 2 | -27.828 | 0.034 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | -35.038 | 0.323 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.754 | 0.28 | air | asphere |
| 6 | -20.483 | 0.464 | 1.639 / 23.5 | element 3, asphere |
| 7 | -7.038 | 0.057 | air | asphere |
| 8 | -5.608 | 0.365 | 1.544 / 55.9 | element 4, asphere |
| 9 | -59.962 | 1.298 | air | asphere |
| 10 | -3.233 | 0.495 | 1.535 / 55.7 | element 5, asphere |
| 11 | 322.581 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.8268 | 2.5554E-01 | -2.4998E-01 | 2.447E-01 | -1.9673E-01 | 9.1278E-02 | -2.794E-02 |
| 2 | 20.602 | -1.0331E-01 | 1.2131E-01 | -3.717E-02 | -8.0838E-02 | 5.2985E-02 | -8.4554E-03 |
| 4 | 90 | -1.8093E-02 | 1.6349E-01 | 6.105E-01 | -2.5532E+00 | 3.5334E+00 | -1.7262E+00 |
| 5 | 0.517 | 1.4035E-01 | 8.7522E-02 | 1.3062E+00 | -5.0483E+00 | 9.2901E+00 | -6.1258E+00 |
| 6 | 90 | -1.4253E-01 | 3.1663E-01 | -3.2651E-01 | 7.8441E-01 | -5.3604E-01 | 0 |
| 7 | -0.29484 | -3.6938E-01 | 1.4572E+00 | -3.627E+00 | 4.863E+00 | -2.4713E+00 | 0 |
| 8 | -58.665 | -1.722E-01 | 1.1366E+00 | -2.7395E+00 | 1.7421E+00 | 1.6822E+00 | -1.8368E+00 |
| 9 | -90 | 1.5629E-01 | 1.8766E-01 | -9.4301E-01 | 1.1954E+00 | -6.7128E-01 | 1.4451E-01 |
| 10 | -55.91 | -2.1463E-01 | 1.7268E-01 | -5.5252E-02 | 1.1542E-03 | -1.874E-03 | 1.1581E-03 |
| 11 | -75.487 | -9.8513E-02 | 2.6127E-02 | 1.2463E-02 | -9.8563E-03 | 1.8562E-03 | -1.0129E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.0219 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.56 | mm | 0.132 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.4 | mm | 0.0912 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
