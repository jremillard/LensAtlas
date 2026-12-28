# Zoom lens, 11 elements, 4 to 38.4 mm, f/3.5 to 5.6

- lens: US8264780B2/table-13
- source: US8264780B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 38.4
- f_number: 3.5 to 5.6
- half_field_deg: 40.6 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 6 aspheric surfaces. The focal length is 4 to 38.4 mm at f/3.5 to 5.6, with a half
field of 40.6 to 4.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 3.5 | 40.6 | 0.4 | 9.065 | 2.4 | 3.143 | 0.595441 |
| 2 | 14.2 | 5.1 | 12.2 | 9.037 | 3.985 | 7.296 | 4.109 | 0.604287 |
| 3 | 38.4 | 5.6 | 4.6 | 15.37 | 1.2 | 10.081 | 2.45 | 0.613273 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.156 | 0.75 | 2.00069 / 25.5 | element 1 |
| 2 | 16.621 | 0.259 | air |  |
| 3 | 18.132 | 2.187 | 1.497 / 81.6 | element 2 |
| 4 | 459.802 | 0.08 | air |  |
| 5 | 20.88 | 1.884 | 1.59282 / 68.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 0.6 | 1.883 / 40.8 | element 4 |
| 8 | 3.944 | 1.339 | air |  |
| 9 | 19.49 | 0.5 | 1.7725 / 49.6 | element 5 |
| 10 | 5.523 | 0.1 | air |  |
| 11 | 5.011 | 1.1 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 10.672 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 4.072 | 1.1 | 1.58313 / 59.5 | element 7, asphere |
| 15 | -13.582 | 0.1 | air | asphere |
| 16 | 7.999 | 1.1 | 1.48749 / 70.4 | element 8 |
| 17 | -7.999 | 0.5 | 1.84666 / 23.8 | element 9 |
| 18 | -14.23 | 0.1 | air |  |
| 19 | 7.466 | 0.5 | 1.90366 / 31.3 | element 10 |
| 20 | 2.771 | d20 | air |  |
| 21 | 12.391 | 1.2 | 1.54358 / 55.7 | element 11, asphere |
| 22 | -54.696 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.51 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.745E-04 | -6.09E-05 | -7.531E-06 | 7.326E-08 |
| 12 | 0 | -1.493E-03 | 1.354E-05 | -2.2E-05 | 1.1E-06 |
| 14 | -1 | -4.342E-04 | 2.04E-04 | 2.1E-05 | 0 |
| 15 | 0 | 9.551E-04 | 2.49E-04 | 1.412E-05 | 0 |
| 21 | 0 | 2.832E-03 | -4.894E-04 | 2.688E-05 | 0 |
| 22 | 0 | 2.765E-03 | -5.004E-04 | 1.778E-05 | 6.207E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6 deg, position 1 | 3.14 | mm | 0.0628 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0071 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.2 deg, position 2 | 3.14 | mm | 0.0628 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 38.4 | mm | 0.154 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0192 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.6 deg, position 3 | 3.14 | mm | 0.0628 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.604287): fB is printed 0.59 for every position; paraxial
  focus of the 3-decimal spaces is 0.604.
- **Doubtful value** `bf_3` (calculated 0.613273): fB is printed 0.59 for every position; paraxial
  focus of the 3-decimal spaces is 0.613.
