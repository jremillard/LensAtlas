# Zoom lens, 14 elements, 6.051 to 29.959 mm, f/3.81 to 5.9

- lens: US8018659B2/example-23
- source: US8018659B2
- example: Numerical Example 23, TABLE-US-00090 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.051 to 29.959
- f_number: 3.81 to 5.9
- half_field_deg: 36.7 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 7 aspheric surfaces. The focal
length is 6.051 to 29.959 mm at f/3.81 to 5.9, with a half field of 36.7 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05085 | 3.8054 | 36.7 | 0.59913 | 8.95504 | 6.66833 | 3.9024 | 5.20992 |
| 2 | 13.53484 | 4.0571 | 15.5 | 5.71699 | 3.84264 | 5.97666 | 3.58864 | 6.214 |
| 3 | 29.95876 | 5.9 | 7.2 | 8.15818 | 1.39602 | 1.19734 | 12.58401 | 1.99936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.1701 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 12.7259 | 2.2 | air |  |
| 3 | infinity | 9.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 33.2166 | 2.1 | 1.7432 / 49.34 | element 2 |
| 6 | -26.5534 | 0.15 | air |  |
| 7 | 27.0559 | 0.1 | 1.66 / 20 | element 3, asphere |
| 8 | 14.6905 | 2 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -50.6585 | d9 | air | asphere |
| 10 | -601.9754 | 0.5 | 1.83481 / 42.71 | element 5 |
| 11 | 12.307 | 1.2 | air | asphere |
| 12 | -13.765 | 0.5 | 1.83481 / 42.71 | element 6 |
| 13 | 8.0593 | 1.3 | 1.94595 / 17.98 | element 7 |
| 14 | 34.8494 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 7.2533 | 2.3 | 1.8061 / 40.92 | element 8, asphere |
| 17 | -40.8368 | 0.15 | air | asphere |
| 18 | 8.7261 | 2.4 | 1.6968 / 55.53 | element 9 |
| 19 | -8.3759 | 0.2 | 1.66 / 20 | element 10 |
| 20 | -18.4148 | 0.5 | 2.095 / 29.4 | element 11 |
| 21 | 5.1627 | d21 | air |  |
| 22 | 8.8983 | 1.6 | 1.5254 / 56.25 | element 12, asphere |
| 23 | 25.918 | d23 | air |  |
| 24 | 12.9331 | 0.6 | 2.095 / 29.4 | element 13 |
| 25 | 7.2378 | 2.3 | 1.51742 / 52.43 | element 14 |
| 26 | -83.6666 | 1 | air |  |
| 27 | infinity | 0.8675 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.9998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.0313 | 1.2722E-05 | -1.0302E-06 | -2.5692E-08 |
| 8 | -0.1603 | 5.696E-05 | -3.1938E-06 | 5.5804E-08 |
| 9 | 0.1383 | 4.202E-05 | -2.4211E-06 | 5.728E-09 |
| 11 | -0.8907 | -4.3081E-05 | 2.0637E-05 | -4.6555E-07 |
| 16 | -0.6054 | 4.4377E-04 | 6.5556E-06 | 2.898E-06 |
| 17 | -0.9025 | 8.4799E-04 | -8.1763E-06 | 5.9727E-06 |
| 22 | -0.6752 | 2.9479E-05 | 3.8672E-06 | -4.5181E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05085 | mm | 0.0242 | printed | TABLE-US-00090 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99981 | mm | 0.006 | printed | TABLE-US-00090 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00090 or the text next to it |
| f_2 | focal length | position 2 | 13.53484 | mm | 0.0541 | printed | TABLE-US-00090 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99981 | mm | 0.00677 | printed | TABLE-US-00090 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00090 or the text next to it |
| f_3 | focal length | position 3 | 29.95876 | mm | 0.12 | printed | TABLE-US-00090 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99981 | mm | 0.015 | printed | TABLE-US-00090 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00090 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
