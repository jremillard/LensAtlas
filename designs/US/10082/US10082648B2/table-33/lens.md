# Wide-angle lens, 6 elements, 6.28 mm, f/1.6

- lens: US10082648B2/table-33
- source: US10082648B2
- example: Table 33, TABLE-US-00033 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.28
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.28 mm at f/1.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.725 | 3.7 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.401 | 3.17 | air | asphere |
| 3 | -8.306 | 2.96 | 1.8208 / 42.7 | element 2, asphere |
| 4 | -7.524 | -0.51 | air | asphere |
| 5 | infinity | 4.51 | air | stop |
| 6 | 24.34 | 3.05 | 1.55032 / 75.5 | element 3 |
| 7 | -10.063 | 0.1 | air |  |
| 8 | 11.469 | 3.45 | 1.58913 / 61.3 | element 4 |
| 9 | -11.469 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 27.671 | 1.42 | air |  |
| 11 | 7.931 | 2.77 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 765 | 3.935 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -5.878E-04 | -2.1924E-05 | -1.0133E-06 | 7.9301E-08 | -1.6694E-09 | 1.2239E-11 |
| 2 | -1 | -1.8427E-05 | -4.0068E-04 | 6.3742E-05 | -9.1011E-06 | 8.3007E-07 | -2.9446E-08 |
| 3 | -1 | -1.306E-03 | -9.4053E-05 | 7.1625E-06 | -4.5859E-07 | -6.1625E-09 | 0 |
| 4 | -1 | -6.8363E-04 | -6.9043E-06 | -1.684E-06 | 2.6085E-07 | -1.3126E-08 | 0 |
| 11 | 0 | -6.406E-05 | 6.2909E-06 | -8.9757E-08 | -1.0643E-09 | 0 | 0 |
| 12 | 0 | -4.5495E-05 | 2.6809E-05 | -8.4677E-07 | 6.2478E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.28 | mm | 0.0251 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
