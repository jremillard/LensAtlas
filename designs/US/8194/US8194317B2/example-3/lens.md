# Zoom lens, 14 elements, 41.302 to 192.991 mm, f/3.6 to 5.8

- lens: US8194317B2/example-3
- source: US8194317B2
- example: Numerical Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.302 to 192.991
- f_number: 3.6 to 5.8
- half_field_deg: 15.31 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and one aspheric surface. The focal length is
41.302 to 192.991 mm at f/3.6 to 5.8, with a half field of 15.31 to 3.22 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 41.3024 | 3.59997 | 15.3082 | 1.8818 | 6.7906 | 13.0171 | 19.0991 | 21.7754 |
| 2 | 89.3487 | 4.12017 | 6.955 | 28.9308 | 2.0677 | 8.8851 | 12.5989 | 29.6883 |
| 3 | 192.9906 | 5.8006 | 3.2157 | 39.1703 | 3.5347 | 1.1406 | 1.41 | 55.7664 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.386 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 56.2006 | 0 | air |  |
| 3 | 56.2006 | 4.9035 | 1.497 / 81.6 | element 2 |
| 4 | -380.0103 | 0.2031 | air |  |
| 5 | 43.1236 | 4.1114 | 1.48749 / 70.4 | element 3 |
| 6 | 168.4493 | d6 | air |  |
| 7 | 245.6357 | 0.8009 | 1.90366 / 31.3 | element 4 |
| 8 | 18.7367 | 2.182 | air |  |
| 9 | 27.7507 | 2.2733 | 1.84666 / 23.8 | element 5 |
| 10 | -192.775 | d10 | air |  |
| 11 | -43.669 | 0.8029 | 1.83481 / 42.7 | element 6 |
| 12 | 22.5431 | 0.1 | air |  |
| 13 | 21.1194 | 1.4779 | 1.92286 / 20.9 | element 7 |
| 14 | 44.9677 | 9.6364 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -2674.4619 | 1.9955 | 1.497 / 81.6 | element 8 |
| 17 | -44.585 | 4.028 | air |  |
| 18 | 313.8318 | 1.7559 | 1.58913 / 61.3 | element 9 |
| 19 | -78.0812 | 0.6269 | air |  |
| 20 | 151.5904 | 2.1421 | 1.92286 / 20.9 | element 10 |
| 21 | 39.3754 | 1.4116 | air |  |
| 22 | 68.8371 | 2.7169 | 1.497 / 81.6 | element 11 |
| 23 | -45.9082 | 0.2 | air |  |
| 24 | 31.5475 | 2.7131 | 1.58913 / 61.3 | element 12 |
| 25 | -218.7851 | d25 | air |  |
| 26 | -2859.549 | 0.8962 | 1.68966 / 53 | element 13 |
| 27 | 16.5632 | 0.5876 | air | asphere |
| 28 | 21.7099 | 1.3 | 1.84666 / 23.8 | element 14 |
| 29 | 34.3624 | d29 | air |  |
| 30 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 0.00136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | -1.38925E-05 | -7.9468E-08 | 1.02088E-09 | -1.01779E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.3024 | mm | 0.165 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.3082 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 89.3487 | mm | 0.357 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.955 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 192.9906 | mm | 0.772 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.08993 | mm | 0.0965 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2157 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
