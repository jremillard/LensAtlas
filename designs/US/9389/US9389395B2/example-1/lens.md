# Miniature camera lens, 4 elements, 2.82 mm, f/2.3

- lens: US9389395B2/example-1
- source: US9389395B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.3
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.82 mm at f/2.3, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.18 | 0.541 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -5.661 | 0.053 | air | 2 in the patent, asphere |
| 4 | -2.977 | 0.19 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | 9.657 | 0.454 | air | 4 in the patent, asphere |
| 6 | -2.123 | 0.739 | 1.5348 / 55.66 | 5 in the patent, element 3, asphere |
| 7 | -0.613 | 0.044 | air | 6 in the patent, asphere |
| 8 | 16.194 | 0.374 | 1.5348 / 55.66 | 7 in the patent, element 4, asphere |
| 9 | 0.639 | 0.23 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.638 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.17E-02 | 4.515E-01 | -2.817E+00 | 6.805E+00 | -7.731E+00 | 0 | 0 |
| 3 | 0 | 2.253E-01 | -1.478E+00 | 4.213E-01 | 3.311E+00 | -4.425E+00 | 0 | 0 |
| 4 | 0 | 7.881E-01 | -2.821E+00 | 3.625E+00 | -3.835E-01 | -1.333E+00 | 0 | 0 |
| 5 | -9.778 | 6.377E-01 | -2.697E-01 | -7.612E+00 | 4.56E+01 | -1.22E+02 | 1.665E+02 | -9.143E+01 |
| 6 | 0 | 2.909E-02 | 1.882E-01 | -2.127E+00 | 4.681E+00 | -4.499E+00 | 1.308E+00 | 0 |
| 7 | -4.069 | -2.226E-01 | 1.632E-01 | -2.824E-01 | 2.705E-01 | -1.388E-01 | 1.613E-01 | -8.158E-02 |
| 8 | 0 | -1.923E-01 | -1.623E-01 | 2.968E-01 | -1.377E-01 | 2.047E-02 | 1.973E-03 | -6.207E-04 |
| 9 | -6.25 | -2.05E-01 | 1.49E-01 | -9.805E-02 | 4.63E-02 | -1.426E-02 | 2.475E-03 | -1.787E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
