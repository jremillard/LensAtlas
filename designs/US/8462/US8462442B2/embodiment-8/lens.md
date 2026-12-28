# Zoom lens, 8 elements, 6.457 to 42.247 mm, f/3.48 to 6

- lens: US8462442B2/embodiment-8
- source: US8462442B2
- example: Embodiment 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.457 to 42.247
- f_number: 3.48 to 6
- half_field_deg: 33.69 to 5.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.457 to 42.247 mm at f/3.48 to 6,
with a half field of 33.69 to 5.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.4574 | 3.48441 | 33.6859 | 0.5 | 16.3104 | 3.9153 | 6.1642 | 0.497335 |
| 2 | 16.4608 | 4.02826 | 13.2167 | 10.648 | 5.0694 | 4.5004 | 8.6099 | 0.538244 |
| 3 | 42.2472 | 6.00338 | 5.1448 | 18.2636 | 1.45 | 18.5216 | 2.6566 | 0.503387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.31477 | 0.7 | 2.00069 / 25.5 | element 1 |
| 2 | 15.00954 | 3 | 1.7725 / 49.6 | element 2 |
| 3 | 134.0089 | d3 | air |  |
| 4 | -74.12426 | 0.95 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.74093 | 1.4746 | air | asphere |
| 6 | 8.22686 | 1.7 | 2.14422 / 17.5 | element 4 |
| 7 | 12.83109 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.91431 | 2.6 | 1.80139 / 45.4 | element 5, asphere |
| 10 | 12.75399 | 0.5 | 1.92286 / 20.9 | element 6 |
| 11 | 4.33893 | 0.5 | air |  |
| 12 | 11.87953 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -41.92985 | d13 | air |  |
| 14 | 18.4742 | 1.7 | 1.8061 / 40.7 | element 8, asphere |
| 15 | -157.5394 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.74359E-06 | 1.89171E-06 | -3.03762E-08 | 2.2923E-10 |
| 5 | -2.22889 | 1.1513E-03 | -6.7293E-06 | 1.43705E-07 | 1.84035E-09 |
| 9 | -0.326605 | -5.392E-05 | 2.26478E-05 | -6.40369E-06 | 6.2239E-07 |
| 14 | 0 | 4.98088E-05 | 5.35934E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4574 | mm | 0.0258 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49741 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.6859 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 16.4608 | mm | 0.0658 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53833 | mm | 0.00823 | printed | TABLE-US-00030 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.2167 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 42.2472 | mm | 0.169 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5038 | mm | 0.0211 | printed | TABLE-US-00030 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.1448 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
