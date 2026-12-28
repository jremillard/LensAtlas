# Zoom lens, 12 elements, 6.051 to 29.96 mm, f/3.1 to 5.9

- lens: US8018659B2/example-10
- source: US8018659B2
- example: Numerical Example 10, TABLE-US-00038 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.051 to 29.96
- f_number: 3.1 to 5.9
- half_field_deg: 36.8 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 8 aspheric surfaces. The focal
length is 6.051 to 29.96 mm at f/3.1 to 5.9, with a half field of 36.8 to 7.2 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05071 | 3.0985 | 36.8 | 0.59941 | 9.92807 | 9.2397 | 3.05832 | 5.22463 |
| 2 | 13.53489 | 4.1877 | 16 | 5.39336 | 5.13508 | 5.0572 | 7.23901 | 5.22595 |
| 3 | 29.95978 | 5.9 | 7.2 | 9.12734 | 1.40013 | 1.19996 | 14.82278 | 1.4999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.6078 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 13.3707 | 2.8 | air |  |
| 3 | infinity | 10.8 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.8067 | 2.8 | 1.883 / 40.76 | element 2, asphere |
| 6 | -17.614 | 0.1 | 1.63494 / 23.22 | element 3, asphere |
| 7 | -36.1413 | d7 | air | asphere |
| 8 | 85.6702 | 0.5 | 1.83481 / 42.71 | element 4 |
| 9 | 10.5788 | 1.5 | air | asphere |
| 10 | -13.5398 | 0.5 | 1.8061 / 40.92 | element 5 |
| 11 | 14.0475 | 1.4 | 1.94595 / 17.98 | element 6 |
| 12 | -98.7614 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.0967 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 15 | -33.6397 | 0.15 | air | asphere |
| 16 | 9.2703 | 1.6 | 1.6968 / 55.53 | element 8 |
| 17 | -180.4104 | 0.5 | 2.00069 / 25.46 | element 9 |
| 18 | 5.4518 | d18 | air |  |
| 19 | 9.3913 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 20 | 36.3345 | d20 | air |  |
| 21 | -15.8203 | 0.6 | 2.14352 / 17.77 | element 11, asphere |
| 22 | 26.9859 | 2.2 | 1.48749 / 70.23 | element 12 |
| 23 | -7.5455 | 0.6 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.7999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.0656 | -2.0793E-05 | -2.2718E-07 | -1.497E-08 |
| 6 | 0.0281 | -1.6543E-05 | -1.9504E-06 | 4.1524E-08 |
| 7 | -0.0404 | 3.7765E-05 | 2.1488E-07 | -3.4001E-08 |
| 9 | -0.9588 | 1.4918E-04 | 3.3691E-06 | 2.7367E-07 |
| 14 | -0.6078 | -7.2844E-05 | 4.9099E-06 | 5.9322E-08 |
| 15 | -0.1929 | 7.6881E-05 | 7.5157E-06 | -1.3516E-08 |
| 19 | 0.0285 | -2.5544E-04 | 1.4559E-05 | -6.7788E-07 |
| 21 | 0.2758 | 1.601E-04 | -2.5583E-05 | 9.6944E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05071 | mm | 0.0242 | printed | TABLE-US-00038 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79995 | mm | 0.006 | printed | TABLE-US-00038 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00038 or the text next to it |
| f_2 | focal length | position 2 | 13.53489 | mm | 0.0541 | printed | TABLE-US-00038 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79995 | mm | 0.00677 | printed | TABLE-US-00038 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00038 or the text next to it |
| f_3 | focal length | position 3 | 29.95978 | mm | 0.12 | printed | TABLE-US-00038 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79995 | mm | 0.015 | printed | TABLE-US-00038 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
