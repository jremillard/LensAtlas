# Zoom lens, 16 elements, 28.78 to 102.35 mm, f/3.6 to 5.7

- lens: US9726865B2/embodiment-3
- source: US9726865B2
- example: Numerical Embodiment 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.78 to 102.35
- f_number: 3.6 to 5.7
- half_field_deg: 38 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.78 to 102.35 mm at f/3.6 to 5.7, with a half field
of 38 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.78 | 3.6 | 38 | 3 | 20.226 | 1.5 | 12.694 | 44.000002 |
| 2 | 55 | 4.6 | 20.9 | 16.932 | 7.624 | 9.46 | 6.174 | 58.472088 |
| 3 | 102.35 | 5.7 | 11.5 | 40.962 | 1.7 | 14.621 | 1.964 | 75.116705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.489 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 109.074 | 5.01 | 1.59522 / 67.7 | element 2 |
| 3 | -742.721 | 0.1 | air |  |
| 4 | 46.196 | 4.39 | 1.58267 / 46.4 | element 3 |
| 5 | 68.86 | d5 | air |  |
| 6 | 66.225 | 0.25 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 66.224 | 1.1 | 1.91082 / 35.2 | element 5 |
| 8 | 16.397 | 7.02 | air |  |
| 9 | -61.511 | 0.82 | 1.741 / 52.7 | element 6 |
| 10 | 45.418 | 0.59 | air |  |
| 11 | 30.795 | 4.34 | 1.80518 / 25.4 | element 7 |
| 12 | -33.985 | 0.51 | air |  |
| 13 | -25.592 | 0.8 | 1.883 / 40.8 | element 8 |
| 14 | -240.507 | d14 | air |  |
| 15 | infinity | 2.92 | air | stop |
| 16 | 76.632 | 5.17 | 1.6516 / 58.5 | element 9 |
| 17 | -47.417 | 0.1 | air |  |
| 18 | 25.212 | 1 | 1.80518 / 25.4 | element 10 |
| 19 | 15.5 | 5.89 | 1.497 / 81.6 | element 11 |
| 20 | -109.942 | d20 | air |  |
| 21 | -49.359 | 0.8 | 1.72342 / 38 | element 12 |
| 22 | 20.047 | 2.64 | 1.84666 / 23.8 | element 13 |
| 23 | 106.89 | d23 | air |  |
| 24 | 199.948 | 5.76 | 1.61881 / 63.8 | element 14, asphere |
| 25 | -29.536 | 0.1 | air | asphere |
| 26 | -339.11 | 1 | 1.66998 / 39.3 | element 15 |
| 27 | 17.914 | 6.61 | 1.53775 / 74.7 | element 16 |
| 28 | 135.508 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.368E-06 | 2.884E-09 | -1.494E-11 | 1.467E-13 |
| 24 | 0 | -4.098E-06 | -1.38E-08 | 7.233E-10 | -5.479E-13 |
| 25 | 0 | 9.75E-06 | 6.033E-09 | 2.891E-10 | 1.235E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.78 | mm | 0.115 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44 | mm | 0.176 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.48 | mm | 0.234 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 102.35 | mm | 0.409 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.13 | mm | 0.301 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.5 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
