# Zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.5 to 6

- lens: US8416508B2/table-6
- source: US8416508B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 10.5
- f_number: 3.5 to 6
- half_field_deg: 41.6 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Imaging device". It has 6 elements and 10 aspheric
surfaces. The focal length is 3.7 to 10.5 mm at f/3.5 to 6, with a half field of 41.6 to 15.5
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 3.5 | 41.6 | 7.733 | 2 | 3.036 | 0.000425 |
| 2 | 6.2 | 4.7 | 26.8 | 3.917 | 5.428 | 3.425 | -0.000449 |
| 3 | 10.5 | 6 | 15.5 | 0.399 | 1.491 | 10.88 | 0.000488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.7725 / 49.6 | element 1 |
| 2 | 5.41 | 0.75 | air |  |
| 3 | infinity | 4.27 | 1.744 / 44.9 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | -120 | 0.5 | 1.54358 / 55.7 | element 2, asphere |
| 6 | 4.1 | 0.18 | air | asphere |
| 7 | 3.94 | 1.15 | 1.60641 / 27.2 | element 3, asphere |
| 8 | 17.72 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 3.62 | 2.1 | 1.4971 / 81.6 | element 4, asphere |
| 11 | -4.6 | 0.67 | air | asphere |
| 12 | -120 | 0.6 | 1.60641 / 27.2 | element 5, asphere |
| 13 | 4.16 | d13 | air | asphere |
| 14 | -240 | 1 | 1.54358 / 55.7 | element 6, asphere |
| 15 | -12.28 | d15 | air | asphere |
| 16 | infinity | 3.6 | 1.744 / 44.9 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.445 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 5.741E-04 | 1.283E-04 | 6.7E-07 |
| 6 | 0 | -9.27E-03 | 1.614E-03 | -7.9E-05 |
| 7 | 0 | -9.48E-03 | 1.117E-03 | -6.94E-05 |
| 8 | 0 | -9.5E-04 | -5.14E-05 | 0 |
| 10 | 0 | -2.507E-03 | -1.94E-04 | -1.063E-04 |
| 11 | 0 | 6.909E-03 | -1.657E-03 | 8.58E-05 |
| 12 | 0 | 1.667E-03 | -2.288E-03 | 3.98E-04 |
| 13 | 0 | 8.5E-05 | -4.785E-04 | 3.152E-04 |
| 14 | 0 | -1.305E-03 | -3.332E-04 | 5.71E-06 |
| 15 | 0 | -1.46E-03 | -2.502E-04 | -3E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 2.57 | mm | 0.0514 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 2.86 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.5 deg, position 3 | 2.86 | mm | 0.0572 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
