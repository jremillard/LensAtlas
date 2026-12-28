# Zoom lens, 14 elements, 4.45 to 73.302 mm, f/3.44 to 6.14

- lens: US8576492B2/embodiment-6
- source: US8576492B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 73.302
- f_number: 3.44 to 6.14
- half_field_deg: 44.9 to 2.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.45 to 73.302 mm at f/3.44 to 6.14,
with a half field of 44.9 to 2.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 3.44047 | 44.8967 | 0.3 | 19.2741 | 2.4026 | 5.4497 | 0.498874 |
| 2 | 18.0951 | 4.99381 | 11.9877 | 12.5338 | 6.3027 | 10.8191 | 3.9262 | 0.494472 |
| 3 | 73.3017 | 6.13817 | 2.9917 | 24.2209 | 0.8571 | 13.5974 | 6.1058 | 0.452782 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.2525 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 26.1645 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 26.1645 | 2.7677 | 1.497 / 81.6 | element 3 |
| 4 | -665.8708 | 0.15 | air |  |
| 5 | 24.0701 | 1.8293 | 1.618 / 63.4 | element 4 |
| 6 | 70.0862 | d6 | air |  |
| 7 | 81.2486 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.3648 | 3.4849 | air | asphere |
| 9 | -8.4164 | 0.3 | 1.7725 / 49.6 | element 6 |
| 10 | 673.4142 | 0.4216 | air |  |
| 11 | 31.113 | 1.1424 | 1.94595 / 18 | element 7 |
| 12 | -31.113 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 8.1262 | 1.8734 | 1.58332 / 59.1 | element 8, asphere |
| 15 | -15.3868 | 0.9851 | air | asphere |
| 16 | 8.6345 | 1.8016 | 1.5168 / 64.2 | element 9 |
| 17 | -27.6469 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -27.6469 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 6.4118 | 0.4596 | air |  |
| 20 | 20.1994 | 1.1191 | 1.5431 / 56 | element 12 |
| 21 | -13.8801 | d21 | air |  |
| 22 | 67.4769 | 0.3 | 1.83481 / 42.7 | element 13 |
| 23 | 12.0436 | d23 | air |  |
| 24 | 9.1715 | 1.8818 | 1.5431 / 56 | element 14, asphere |
| 25 | -164.3047 | 3.6407 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.23786E-04 | 3.66448E-05 | -1.06013E-06 | 1.00154E-08 | 0 | 0 | 0 |
| 8 | 0 | -4.75344E-04 | -1.50151E-05 | 8.86557E-06 | -7.66806E-07 | 3.85951E-08 | -8.58029E-10 | 1.55704E-12 |
| 14 | 0 | -6.1761E-04 | -1.27913E-05 | -5.01159E-06 | 3.57293E-07 | -3.16898E-08 | 0 | 0 |
| 15 | 0 | -2.21972E-04 | -1.71845E-05 | -3.42507E-06 | 1.05513E-07 | -1.50385E-08 | 0 | 0 |
| 24 | 0 | 1.1428E-04 | 1.52328E-05 | -2.82688E-06 | 1.17459E-07 | -3.65809E-09 | 0 | 0 |
| 25 | 0 | 5.10887E-04 | -1.82374E-05 | -5.43331E-07 | -2.93424E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49889 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.8967 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 18.0951 | mm | 0.0724 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49462 | mm | 0.00905 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.9877 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 73.3017 | mm | 0.293 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45413 | mm | 0.0367 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.9917 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
