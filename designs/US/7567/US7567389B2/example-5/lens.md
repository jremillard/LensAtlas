# Zoom lens, 9 elements, 3.753 to 18.012 mm, f/3.5 to 6

- lens: US7567389B2/example-5
- source: US7567389B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.753 to 18.012
- f_number: 3.5 to 6
- half_field_deg: 38.6 to 8.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 9 elements and 6 aspheric surfaces. The focal length is 3.753 to 18.012
mm at f/3.5 to 6, with a half field of 38.6 to 8.74 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.753 | 3.5 | 38.601 | 7.6412 | 0.4079 | 8.2412 | 4.0366 | 2.9477 | 0.501705 |
| 2 | 8.256 | 4.719 | 18.422 | 4.3702 | 3.6789 | 4.9702 | 1.2435 | 9.0118 | 0.502364 |
| 3 | 18.012 | 6 | 8.739 | 0.4 | 7.6491 | 1 | 0.6535 | 13.572 | 0.501556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.293 | 0.7 | 1.8047 / 40.95 | element 1 |
| 2 | 6.632 | 2.825 | air | asphere |
| 3 | infinity | 8.5 | 1.90366 / 31.31 |  |
| 4 | infinity | d4 | air |  |
| 5 | 10.559 | 2.1 | 1.58913 / 61.24 | element 2, asphere |
| 6 | -8.492 | 0.4 | 1.84666 / 23.78 | element 3 |
| 7 | -11.287 | d7 | air |  |
| 8 | -10.942 | 0.4 | 1.8061 / 40.73 | element 4 |
| 9 | 4.505 | 1.2 | 1.92286 / 20.88 | element 5 |
| 10 | 13.597 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.197 | 1.65 | 1.58913 / 61.24 | element 6, asphere |
| 13 | -18.281 | 0.1 | air |  |
| 14 | 55.23 | 0.4 | 1.834 / 37.35 | element 7 |
| 15 | 2.788 | 2.25 | 1.58913 / 61.24 | element 8 |
| 16 | -16.311 | d16 | air | asphere |
| 17 | 27.631 | 0.7 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 5.912 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.169E-04 | -9.6428E-06 | 2.649E-07 | -8.0563E-09 |
| 5 | 0 | -2.3013E-04 | -9.0443E-06 | 9.5299E-07 | -4.2327E-08 |
| 12 | 0 | -1.1094E-03 | 4.7004E-05 | -2.3625E-05 | 1.9117E-06 |
| 16 | 0 | 6.3701E-04 | 2.6809E-04 | -7.657E-05 | 5.883E-06 |
| 17 | 0 | -4.4082E-04 | 5.8445E-04 | -9.2191E-05 | 2.2598E-06 |
| 18 | 0 | 1.209E-04 | 3.1909E-04 | 3.7296E-06 | -8.8357E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.753 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4999 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.601 deg, position 1 | 2.848 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.256 | mm | 0.033 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4999 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.422 deg, position 2 | 2.848 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.012 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4999 | mm | 0.00901 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.739 deg, position 3 | 2.848 | mm | 0.057 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
