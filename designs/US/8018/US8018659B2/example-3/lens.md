# Zoom lens, 12 elements, 6.055 to 29.959 mm, f/3.06 to 5.9

- lens: US8018659B2/example-3
- source: US8018659B2
- example: Numerical Example 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.055 to 29.959
- f_number: 3.06 to 5.9
- half_field_deg: 36.6 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.055 to 29.959 mm at f/3.06 to 5.9, with a half field of 36.6 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05491 | 3.0554 | 36.6 | 0.59584 | 10.03824 | 9.95642 | 3.15969 | 5.37101 |
| 2 | 13.5341 | 4.2313 | 16 | 5.29416 | 5.33157 | 5.35436 | 7.87787 | 5.25294 |
| 3 | 29.95934 | 5.9 | 7.2 | 9.235 | 1.39909 | 1.19839 | 15.28821 | 2.0007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4822 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 10.7172 | 3.3 | air |  |
| 3 | infinity | 11.5 | 1.7725 / 49.6 | element 2 |
| 4 | -41.1907 | 0.2 | air |  |
| 5 | 21.9544 | 2.8 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -33.1 | d6 | air |  |
| 7 | 65.5477 | 0.5 | 1.83481 / 42.71 | element 4 |
| 8 | 11.1363 | 1.5 | air | asphere |
| 9 | -13.5808 | 0.5 | 1.8061 / 40.92 | element 5 |
| 10 | 14.964 | 1.7 | 1.94595 / 17.98 | element 6 |
| 11 | -189.2732 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.7357 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 14 | -31.0488 | 0.15 | air | asphere |
| 15 | 11.3642 | 1.3625 | 1.6968 / 55.53 | element 8 |
| 16 | -469.2304 | 0.5 | 2.00069 / 25.46 | element 9 |
| 17 | 5.9089 | d17 | air |  |
| 18 | 11.377 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 19 | 35.1726 | d19 | air |  |
| 20 | -16.1163 | 0.6 | 2.14352 / 17.77 | element 11, asphere |
| 21 | 62.3403 | 2 | 1.51633 / 64.14 | element 12 |
| 22 | -8.4687 | 1 | air |  |
| 23 | infinity | 0.8675 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.2996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0593 | 8.2003E-06 | 1.681E-08 | -3.756E-10 |
| 8 | -0.9593 | 1.8122E-04 | -5.2384E-06 | 5.9665E-07 |
| 13 | -0.6152 | 5.6835E-05 | -5.1648E-06 | 3.7552E-07 |
| 14 | -0.1858 | 3.0748E-04 | -7.5365E-06 | 4.0155E-07 |
| 18 | 0.0181 | -9.9657E-05 | 4.9173E-06 | -1.8905E-06 |
| 20 | 0.2476 | -2.7484E-04 | 2.0109E-05 | 5.374E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05491 | mm | 0.0242 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.29963 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.6 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 13.5341 | mm | 0.0541 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.29963 | mm | 0.00677 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 29.95934 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.29963 | mm | 0.015 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
