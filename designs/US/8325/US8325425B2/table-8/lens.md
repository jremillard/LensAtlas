# Zoom lens, 8 elements, 6.798 to 44.474 mm, f/3.4 to 4.59

- lens: US8325425B2/table-8
- source: US8325425B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.798 to 44.474
- f_number: 3.4 to 4.59
- half_field_deg: 32.05 to 4.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 6.798 to 44.474 mm at f/3.4 to 4.59,
with a half field of 32.05 to 4.92 degrees. The table gives 3 positions.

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
| 1 | 6.7983 | 3.40234 | 32.053 | 0.6 | 14.7539 | 2.5571 | 7.6688 | 0.502632 |
| 2 | 17.3294 | 3.91077 | 12.6173 | 11.2009 | 5.4351 | 3.2145 | 9.7429 | 0.527282 |
| 3 | 44.4739 | 4.59471 | 4.9207 | 20.8199 | 1.45 | 13.2 | 2.5063 | 0.503368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.11164 | 0.8 | 2.0017 / 20.6 | element 1 |
| 2 | 15.12358 | 2.5 | 1.8042 / 46.5 | element 2 |
| 3 | 88.24478 | d3 | air | asphere |
| 4 | -69.21321 | 1 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 4.93236 | 1.0957 | air | asphere |
| 6 | 7.22589 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 14.3527 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.94313 | 2.1 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 10.82877 | 0.8 | 1.92286 / 20.9 | element 6 |
| 11 | 4.47121 | 0.5 | air |  |
| 12 | 11.90782 | 1.5 | 1.8042 / 46.5 | element 7 |
| 13 | -39.79054 | d13 | air |  |
| 14 | 20.42889 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -248.534 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.27928E-06 | 3.00081E-10 | 0 | 0 |
| 4 | 0 | 5.20294E-05 | -4.16769E-08 | 0 | 0 |
| 5 | -2.47053 | 2.06679E-03 | -2.74077E-05 | 6.95651E-07 | -4.23395E-09 |
| 9 | -0.461701 | 8.60229E-05 | 2.31646E-05 | -4.52966E-06 | 4.13883E-07 |
| 14 | 0 | 2.57276E-05 | 3.06354E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7983 | mm | 0.0272 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50271 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.053 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 17.3294 | mm | 0.0693 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52741 | mm | 0.00866 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6173 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 44.4739 | mm | 0.178 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50364 | mm | 0.0222 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.9207 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
