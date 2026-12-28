# Zoom lens, 7 elements, 3.215 to 8.497 mm, f/2.8 to 4.96

- lens: US8085477B2/example-1
- source: US8085477B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.215 to 8.497
- f_number: 2.8 to 4.96
- half_field_deg: 38.5 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length
is 3.215 to 8.497 mm at f/2.8 to 4.96, with a half field of 38.5 to 14.55 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.21529 | 2.8 | 38.5 | 4.5594 | 0.69384 | 2.10201 | 0.31811 |
| 2 | 5.21096 | 3.571 | 23.2 | 1.95683 | 2.86599 | 1.68368 | 0.31815 |
| 3 | 8.49737 | 4.9593 | 14.55 | 0.50075 | 5.75829 | 0.79505 | 0.31765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5026 | 0.6 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 2.1971 | 0.5 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 2.5878 | d3 | air | asphere |
| 4 | infinity | -0.0989 | air | stop |
| 5 | 1.5161 | 0.5 | 1.53071 / 55.69 | element 3, asphere |
| 6 | 3.262 | 0.1 | 1.63387 / 23.38 | element 4 |
| 7 | 1.4924 | 0.5282 | air | asphere |
| 8 | 3.1393 | 0.7 | 1.53071 / 55.69 | element 5, asphere |
| 9 | -6.2747 | d9 | air |  |
| 10 | -5.2682 | 1 | 1.53071 / 55.69 | element 6 |
| 11 | -2.1837 | d11 | air | asphere |
| 12 | -2.5564 | 0.4 | 1.53071 / 55.69 | element 7, conic |
| 13 | 1590.4624 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.0028 | -1.137E-02 | 5.5851E-04 | -6.0457E-06 |
| 2 | -0.1905 | 1.3525E-02 | -1.1424E-02 | 1.142E-03 |
| 3 | -0.096 | -1.9989E-02 | -1.3814E-03 | 2.5507E-04 |
| 5 | -2.9771 | 4.3512E-02 | -1.6218E-02 | 0 |
| 7 | 0 | -8.4636E-02 | 1.1205E-02 | -1.9411E-02 |
| 8 | -0.2959 | -2.4094E-02 | -4.743E-04 | -1.8561E-03 |
| 11 | -2.2427 | -7.8393E-03 | 5.242E-04 | -4.277E-05 |
| 12 | -1.5737 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.21529 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31811 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 5.21096 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.31815 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 8.49737 | mm | 0.034 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.31765 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
