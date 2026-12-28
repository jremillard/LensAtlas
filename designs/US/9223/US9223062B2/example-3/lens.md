# Miniature camera lens, 4 elements, 2.88 mm, f/2.04

- lens: US9223062B2/example-3
- source: US9223062B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.04
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.88 mm at f/2.04, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.468 | 0.672 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -4.375 | 0.03 | air | 2 in the patent, asphere |
| 4 | -5.883 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 3.685 | 0.464 | air | 4 in the patent, asphere |
| 6 | -3.178 | 0.815 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.677 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.537 | 0.407 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.584 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.476 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8696 | -5.026E-02 | -2.862E-02 | -1.403E-01 | 1.778E-01 | -3.444E-01 | 0 | 0 |
| 3 | 0 | 3.342E-01 | -2.587E+00 | 5.997E+00 | -6.734E+00 | 2.844E+00 | 0 | 0 |
| 4 | 0 | 3.947E-01 | -2.618E+00 | 6.024E+00 | -6.538E+00 | 2.852E+00 | 0 | 0 |
| 5 | -0.3749 | 2.103E-01 | -4.832E-01 | 8.413E-01 | -5.807E-01 | 1.911E-01 | 0 | 0 |
| 6 | 2.899 | 1.164E-01 | -3.02E-01 | 4.881E-01 | -1.036E+00 | 1.657E+00 | -1.431E+00 | 5.161E-01 |
| 7 | -4.281 | -1.777E-01 | 6.175E-02 | -1.403E-03 | 3.722E-03 | -5.267E-02 | 7.486E-02 | -2.464E-02 |
| 8 | 0 | -3.266E-01 | 1.185E-01 | 5.445E-03 | -5.885E-03 | -2.689E-03 | 1.46E-03 | -1.777E-04 |
| 9 | -4.864 | -1.709E-01 | 1.09E-01 | -5.331E-02 | 1.689E-02 | -3.202E-03 | 3.031E-04 | -8.942E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
