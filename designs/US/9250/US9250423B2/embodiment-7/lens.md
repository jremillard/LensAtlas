# Zoom lens, 12 elements, 45.4 to 144 mm, f/4.15 to 5.77

- lens: US9250423B2/embodiment-7
- source: US9250423B2
- example: Embodiment 7, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.4 to 144
- f_number: 4.15 to 5.77
- half_field_deg: 13.49 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.4 to 144 mm at f/4.15 to 5.77, with a half field of 13.49 to 4.27
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.3999 | 4.15203 | 13.4858 | 6.1971 | 17.3907 | 1.5112 | 17.1882 | 1.1633 |
| 2 | 80.8499 | 5.22315 | 7.5561 | 21.3946 | 7.6502 | 3.8338 | 18.6043 | 7.1651 |
| 3 | 143.9999 | 5.76501 | 4.2749 | 43.7901 | 0.7044 | 1.5118 | 25.0617 | 9.9754 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.6275 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 34.1869 | 4.1758 | 1.5168 / 64.2 | element 2 |
| 3 | -266.4053 | d3 | air |  |
| 4 | -126.5623 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.3702 | 2.2609 | 1.94595 / 18 | element 4 |
| 6 | 56.2397 | 1.1246 | air |  |
| 7 | -54.9189 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 76.692 | d8 | air |  |
| 9 | 20.8252 | 3.0573 | 1.80998 / 40.9 | element 6 |
| 10 | -106.0636 | 0.257 | air | asphere |
| 11 | 13.9685 | 3.5347 | 1.72916 / 54.7 | element 7 |
| 12 | -202.8048 | 1.4622 | 2.001 / 29.1 | element 8 |
| 13 | 11.1795 | 3.6799 | air |  |
| 14 | infinity | 2.1503 | air | stop |
| 15 | 22.3195 | 1.9502 | 1.4971 / 81.6 | element 9 |
| 16 | -70.7309 | d16 | air | asphere |
| 17 | 42.9509 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.7672 | d18 | air |  |
| 19 | -22.2371 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -57.6531 | d20 | air |  |
| 21 | -70.4951 | 2.2855 | 1.84666 / 23.8 | element 12 |
| 22 | -27.3542 | 18.4702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.35452E-05 | 5.22629E-09 | -4.0236E-10 | 2.42184E-12 |
| 16 | 0 | 1.45765E-05 | -2.71335E-07 | 1.00628E-08 | -1.15748E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.3999 | mm | 0.182 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4858 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 80.8499 | mm | 0.323 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5561 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 143.9999 | mm | 0.576 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2749 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
