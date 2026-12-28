# Zoom lens, 13 elements, 4.59 to 36.2 mm, f/1.65 to 5

- lens: US10330901B2/embodiment-4
- source: US10330901B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 36.2
- f_number: 1.65 to 5
- half_field_deg: 69.4 to 8.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
zoom lens and image pickup system having the zoom lens". It has 13 elements and 4 aspheric surfaces.
The focal length is 4.59 to 36.2 mm at f/1.65 to 5, with a half field of 69.4 to 8.46 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 1.65 | 69.4 | 50.36 | 2.92 | 1.79 | 8.13 |
| 2 | 10.16 | 2.73 | 30.4 | 31.48 | 6.08 | 22.49 | 3.14 |
| 3 | 36.2 | 5 | 8.46 | 3.16 | 28.77 | 28.12 | 3.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.384 | 1.9 | 1.91082 / 35.3 | element 1 |
| 2 | 21.286 | 7.07 | air |  |
| 3 | 52.09 | 1.3 | 1.59522 / 67.7 | element 2 |
| 4 | 15.001 | 10.71 | air |  |
| 5 | -46.673 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 47.874 | 0.12 | air |  |
| 7 | 32.453 | 2.11 | 1.99692 / 16.4 | element 4 |
| 8 | 65.239 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 22.569 | 3.82 | 1.88202 / 37.2 | element 5, asphere |
| 11 | -87.741 | 2.14 | air | asphere |
| 12 | 29.118 | 2.03 | 1.497 / 81.5 | element 6 |
| 13 | -105.176 | 0.6 | 1.84666 / 23.9 | element 7 |
| 14 | 16.837 | 0.74 | air |  |
| 15 | 27.46 | 3.1 | 1.497 / 81.5 | element 8 |
| 16 | -22.933 | d16 | air |  |
| 17 | -16.58 | 0.5 | 1.58313 / 59.4 | element 9, asphere |
| 18 | 24.438 | 5.3 | air | asphere |
| 19 | -26.969 | 2.53 | 1.7725 / 49.6 | element 10 |
| 20 | -15.267 | d20 | air |  |
| 21 | 18.113 | 4.34 | 1.59522 / 67.7 | element 11 |
| 22 | -567.696 | 0.11 | air |  |
| 23 | 52.031 | 3.56 | 1.59522 / 67.7 | element 12 |
| 24 | -28.137 | 0.7 | 1.85478 / 24.8 | element 13 |
| 25 | -173.795 | d25 | air |  |
| 26 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.825793 | 9.12188E-06 | -9.38055E-08 | 1.88023E-09 | -1.23658E-12 |
| 11 | 0 | 2.4146E-05 | -1.0706E-07 | 1.82908E-09 | 0 |
| 17 | 0 | -5.13752E-05 | 2.11295E-06 | -3.19932E-08 | 0 |
| 18 | 9.82383 | -1.42999E-04 | 1.1685E-06 | -5.19165E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.68 | mm | 0.0387 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 69.4 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.16 | mm | 0.0406 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.4 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 36.2 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.69 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.46 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 4.63822): printed BF 4.69 is d25+plate/n+0.40; the paraxial
  focus of the rounded tele data is 4.64.
