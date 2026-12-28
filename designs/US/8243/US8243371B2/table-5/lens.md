# Zoom lens, 11 elements, 4.4 to 63.85 mm, f/3.4 to 6

- lens: US8243371B2/table-5
- source: US8243371B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 63.85
- f_number: 3.4 to 6
- half_field_deg: 45 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 7 aspheric surfaces. The focal length is 4.4 to 63.85 mm at f/3.4 to 6, with a half
field of 45 to 3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.4 | 45 | 0.5 | 18.141 | 6.897 | 2 | 0.590817 |
| 2 | 20 | 4.7 | 10.4 | 17.457 | 5.316 | 10.04 | 7.08 | 0.591748 |
| 3 | 63.85 | 6 | 3.2 | 27.459 | 1.4 | 19.125 | 2.6 | 0.592454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.353 | 0.9 | 2.001 / 29.1 | element 1 |
| 2 | 28.082 | 0.489 | air |  |
| 3 | 32.49 | 2.706 | 1.4586 / 90.2 | element 2 |
| 4 | 1227.295 | 0.1 | air |  |
| 5 | 26.299 | 2.897 | 1.59282 / 68.6 | element 3 |
| 6 | 1000 | d6 | air |  |
| 7 | -1000 | 0.7 | 1.883 / 40.8 | element 4 |
| 8 | 5.657 | 2.524 | air |  |
| 9 | -84.832 | 0.7 | 1.7725 / 49.6 | element 5 |
| 10 | 13.108 | 0.1 | air |  |
| 11 | 10.789 | 1.4 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 53.499 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 5.451 | 1.45 | 1.497 / 81.6 | element 7, asphere |
| 15 | -13.861 | 0.1 | air | asphere |
| 16 | 4.64 | 1.2 | 1.48749 / 70.4 | element 8 |
| 17 | 9.555 | 0.7 | 1.90366 / 31.3 | element 9 |
| 18 | 3.586 | d18 | air |  |
| 19 | 13 | 2.1 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -13.279 | 0.15 | air | asphere |
| 21 | -13.465 | 0.7 | 1.6355 / 23.9 | element 11, asphere |
| 22 | -71.694 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.51 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -9.062E-05 | -1.928E-05 | 3.931E-07 | 0 |
| 12 | 0 | -2.131E-04 | -1.764E-05 | 2.624E-07 | 0 |
| 14 | -1 | -7.1E-05 | 3.833E-05 | 6.951E-07 | 0 |
| 15 | 0 | 1.852E-04 | 5.591E-05 | -8.447E-07 | 0 |
| 19 | 0 | -2.234E-04 | 1.335E-05 | -3E-06 | 0 |
| 20 | 0 | 2.386E-03 | -2.275E-04 | 4.424E-06 | 6.688E-09 |
| 21 | 0 | 2.303E-03 | -2.053E-04 | 6.248E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.0 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.01 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.4 deg, position 2 | 3.7 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 63.85 | mm | 0.255 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0319 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2 deg, position 3 | 3.7 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
