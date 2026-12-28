# Zoom lens, 8 elements, 4.7 to 45.4 mm, f/3.2 to 6

- lens: US8699146B2/table-13
- source: US8699146B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 45.4
- f_number: 3.2 to 6
- half_field_deg: 42.2 to 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 8 elements and 8 aspheric
surfaces. The focal length is 4.7 to 45.4 mm at f/3.2 to 6, with a half field of 42.2 to 4.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.2 | 42.2 | 0.45 | 12.863 | 3.2 | 4.984 | 0.590115 |
| 2 | 16 | 4.6 | 13.6 | 11.746 | 3.594 | 4.694 | 9.668 | 0.590349 |
| 3 | 45.4 | 6 | 4.9 | 22.222 | 0.51 | 15.784 | 4.981 | 0.592657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.496 | 0.9 | 1.84666 / 23.8 | element 1 |
| 2 | 16.112 | 0.32 | air |  |
| 3 | 17.256 | 2.99 | 1.618 / 63.4 | element 2 |
| 4 | -460.464 | d4 | air |  |
| 5 | 322.444 | 0.6 | 1.83481 / 42.7 | element 3 |
| 6 | 5.089 | 2 | air |  |
| 7 | 55.73 | 0.5 | 1.618 / 63.4 | element 4 |
| 8 | 6.834 | 0.05 | air |  |
| 9 | 6.191 | 1.94 | 1.6355 / 23.6 | element 5, asphere |
| 10 | 41.385 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.303 | 2.5 | 1.497 / 81.6 | element 6, asphere |
| 13 | -9.117 | 0.1 | air | asphere |
| 14 | 9.342 | 1 | 1.60641 / 27.2 | element 7, asphere |
| 15 | 3.788 | d15 | air | asphere |
| 16 | 17 | 1.45 | 1.54358 / 55.7 | element 8, asphere |
| 17 | 81.604 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.56 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.395E-04 | -1.946E-06 | -3.33E-07 | -7.559E-08 |
| 10 | 0 | -6.272E-04 | 2.288E-05 | -2.829E-06 | 0 |
| 12 | -1 | -3.28E-04 | 1.099E-04 | -3.866E-05 | 0 |
| 13 | 0 | 6.816E-05 | -4.645E-04 | 2.208E-05 | 0 |
| 14 | 0 | 2.722E-04 | -9.748E-04 | 1.127E-04 | 0 |
| 15 | 0 | 1.421E-03 | -7.549E-04 | 1.411E-04 | 0 |
| 16 | 0 | -2.669E-07 | -1.001E-04 | 5.538E-06 | -1.129E-07 |
| 17 | 0 | -7.003E-06 | -1.081E-04 | 5.394E-06 | -9.902E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.008 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.6 deg, position 2 | 3.98 | mm | 0.0796 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 45.4 | mm | 0.182 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0227 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.9 deg, position 3 | 3.98 | mm | 0.0796 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
