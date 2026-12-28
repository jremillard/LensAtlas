# Zoom lens, 10 elements, 6.521 to 30.989 mm, f/3.3 to 5.1

- lens: US8184388B2/example-3
- source: US8184388B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.521 to 30.989
- f_number: 3.3 to 5.1
- half_field_deg: 33.25 to 6.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 6 aspheric surfaces. The focal length
is 6.521 to 30.989 mm at f/3.3 to 5.1, with a half field of 33.25 to 6.88 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5209 | 3.3 | 33.25325 | 0.41 | 7.79938 | 4.11016 | 3.51854 |
| 2 | 14.0147 | 4.4353 | 15.2698 | 4.27335 | 4.09902 | 9.42923 | 3.35203 |
| 3 | 30.9887 | 5.098 | 6.8791 | 9.2354 | 0.78643 | 12.40227 | 3.12005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0936 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 9.5633 | 3.07 | 1.58233 / 59.3 | element 2 |
| 3 | -156.7532 | d3 | air | asphere |
| 4 | -14.0421 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 5 | 7.3019 | 2.7913 | air | asphere |
| 6 | -5.6436 | 0.41 | 1.61772 / 49.81 | element 4 |
| 7 | 415.5818 | 1.0824 | 1.92286 / 18.9 | element 5 |
| 8 | -17.5973 | d8 | air |  |
| 9 | infinity | -0.1 | air | stop |
| 10 | 7.5909 | 2.2203 | 1.58233 / 59.3 | element 6, asphere |
| 11 | -19.1485 | 0.2 | air | asphere |
| 12 | 3.712 | 1.4106 | 1.48749 / 70.23 | element 7 |
| 13 | 4.6767 | 0.4256 | 1.63387 / 23.38 | element 8 |
| 14 | 6.9588 | 0.4 | 2.10224 / 16.8 | element 9 |
| 15 | 3.7589 | d15 | air |  |
| 16 | 57.566 | 1.9 | 1.53113 / 55.8 | element 10, asphere |
| 17 | -9.9437 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.3595 | 1.8375E-05 | 5.8109E-07 | -2.034E-08 | 1.9804E-10 |
| 4 | -71.6612 | -3.0044E-04 | 5.794E-05 | -1.3391E-06 | 9.2208E-09 |
| 5 | 0.1289 | 1.9042E-03 | -1.4539E-04 | 1.1891E-05 | 4.426E-07 |
| 10 | -4.1034 | 3.1675E-03 | -2.7497E-05 | 4.147E-05 | -2.4844E-06 |
| 11 | 5.0838 | 3.2929E-03 | 6.994E-05 | 3.1589E-05 | 1.2445E-06 |
| 16 | -4987.0414 | 9.1682E-04 | -1.2999E-04 | 8.0596E-06 | -1.9272E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5209 | mm | 0.0261 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.278 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.25325 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.0147 | mm | 0.0561 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.1115 | mm | 0.0204 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.2698 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 30.9887 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.8795 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.8791 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
