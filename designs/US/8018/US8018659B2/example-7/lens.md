# Zoom lens, 12 elements, 6.054 to 29.959 mm, f/3.58 to 5.9

- lens: US8018659B2/example-7
- source: US8018659B2
- example: Numerical Example 7, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.054 to 29.959
- f_number: 3.58 to 5.9
- half_field_deg: 36.7 to 7.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 7 aspheric surfaces. The focal
length is 6.054 to 29.959 mm at f/3.58 to 5.9, with a half field of 36.7 to 7.1 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05384 | 3.5818 | 36.7 | 0.69744 | 8.75348 | 6.58723 | 3.86314 | 4.89004 |
| 2 | 13.53302 | 3.9354 | 15.5 | 5.70509 | 3.75399 | 5.51434 | 4.16093 | 5.66351 |
| 3 | 29.95922 | 5.9 | 7.1 | 8.0362 | 1.41439 | 1.20483 | 12.63108 | 1.50446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.9333 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 13.8272 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 40.801 | 2.2 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -23.9074 | 0.15 | air |  |
| 7 | 17.1132 | 1.8 | 1.8061 / 40.92 | element 3 |
| 8 | -518.0523 | d8 | air |  |
| 9 | -27.8003 | 0.5 | 1.816 / 46.62 | element 4 |
| 10 | 12.0815 | 0.9 | air |  |
| 11 | -15.446 | 0.6 | 1.6935 / 53.21 | element 5, asphere |
| 12 | 10.824 | 0.5 | 1.73 / 16.5 | element 6, asphere |
| 13 | 141.6381 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 6.223 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -23.3251 | 0.15 | air | asphere |
| 17 | 10.1846 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -24.9318 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.3329 | d19 | air |  |
| 20 | 8.9455 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | 26.3255 | d21 | air |  |
| 22 | -49.4362 | 0.6 | 2.14352 / 17.77 | element 11 |
| 23 | 20.079 | 2 | 1.51633 / 64.14 | element 12 |
| 24 | -9.8555 | 0.6 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3202 | 1.2174E-05 | 6.3672E-08 | -6.8681E-10 |
| 11 | -0.2788 | 3.9206E-04 | -5.736E-05 | 2.8799E-06 |
| 12 | -1 | 2E-04 | 0 | 0 |
| 13 | 0.0225 | 3.0156E-04 | -4.7185E-05 | 2.8163E-06 |
| 15 | -0.5926 | -3.5989E-05 | -7.2139E-07 | 1.171E-06 |
| 16 | -0.7618 | 4.1404E-04 | -1.0699E-06 | 1.5036E-06 |
| 20 | -0.7017 | -1.5674E-04 | 6.6734E-06 | -3.1995E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05384 | mm | 0.0242 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50095 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 13.53302 | mm | 0.0541 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50095 | mm | 0.00677 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 29.95922 | mm | 0.12 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50095 | mm | 0.015 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.1 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
