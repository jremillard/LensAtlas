# Zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.8

- lens: US9429767B2/table-11
- source: US9429767B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 19.6
- f_number: 2.48 to 5.8
- half_field_deg: 37.36 to 8.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 10 elements and 10
aspheric surfaces. The focal length is 4.1 to 19.6 mm at f/2.48 to 5.8, with a half field of 37.36
to 8.92 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.48 | 37.36 | 14.118 | 1.689 | 1.5 | 0.371162 |
| 2 | 8.96 | 3.97 | 19.07 | 6.904 | 1.987 | 8.416 | 0.374937 |
| 3 | 19.6 | 5.8 | 8.92 | 0.33 | 11.792 | 5.185 | 0.377986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 413.329 | 0.4 | 1.61881 / 63.9 | element 1, asphere |
| 2 | 4.998 | 1.9 | air | asphere |
| 3 | infinity | 4 | 2.001 / 29.1 |  |
| 4 | infinity | 0.045 | air |  |
| 5 | 79.636 | 1.058 | 1.94594 / 18 | element 2 |
| 6 | -20.687 | 0.298 | air |  |
| 7 | -13.296 | 0.6 | 1.88202 / 37.2 | element 3, asphere |
| 8 | -3858.572 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.528 | 1.95 | 1.55332 / 71.7 | element 4, asphere |
| 11 | -16.564 | 0.116 | air | asphere |
| 12 | 10.067 | 1.369 | 1.497 / 81.6 | element 5 |
| 13 | -78.48 | 0.8 | 1.91082 / 35.3 | element 6 |
| 14 | 5.098 | 0.59 | air |  |
| 15 | 8.443 | 1.434 | 1.59349 / 67 | element 7 |
| 16 | -12.399 | d16 | air |  |
| 17 | -11.639 | 0.637 | 1.92286 / 20.9 | element 8 |
| 18 | -7.921 | 0.735 | air |  |
| 19 | -10.671 | 0.5 | 1.80139 / 45.5 | element 9, asphere |
| 20 | 20.826 | d20 | air | asphere |
| 21 | -719.475 | 1.511 | 1.54358 / 55.7 | element 10, asphere |
| 22 | -10.717 | 0.87 | air | asphere |
| 23 | infinity | 4.6 | 1.7725 / 49.6 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1146E-03 | 4.88785E-05 | -2.35493E-07 | -1.14866E-08 |
| 2 | -0.0743 | -1.31304E-03 | 1.14737E-05 | 5.73374E-07 | 1.44426E-07 |
| 7 | 0 | 8.26077E-05 | -1.23182E-05 | -2.50536E-07 | 1.62564E-07 |
| 8 | 0 | -1.44275E-04 | -1.63341E-05 | 8.84396E-07 | 4.8206E-08 |
| 10 | -3.3388 | 1.8869E-03 | -6.62849E-05 | 3.56631E-06 | -1.3193E-07 |
| 11 | 0 | 5.35022E-04 | -1.21599E-05 | 1.25626E-06 | -8.93156E-08 |
| 19 | 0 | -8.50985E-04 | -6.11072E-05 | 2.58907E-05 | -2.41679E-06 |
| 20 | 0 | -5.5273E-04 | -2.8761E-05 | 1.87358E-05 | -1.76234E-06 |
| 21 | 0 | 5.45326E-04 | -3.20044E-04 | 1.87647E-05 | -9.34587E-07 |
| 22 | 0 | 8.8113E-04 | -3.0826E-04 | 1.4798E-05 | -5.40578E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.36 deg, position 1 | 2.54 | mm | 0.0508 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.07 deg, position 2 | 2.97 | mm | 0.0594 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0098 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.92 deg, position 3 | 3.08 | mm | 0.0616 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
