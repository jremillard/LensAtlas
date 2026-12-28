# Zoom lens, 12 elements, 6.058 to 29.96 mm, f/3.6 to 5.9

- lens: US8018659B2/example-8
- source: US8018659B2
- example: Numerical Example 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.058 to 29.96
- f_number: 3.6 to 5.9
- half_field_deg: 36.7 to 7.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.058 to 29.96 mm at f/3.6 to 5.9, with a half field of 36.7 to 7.1 degrees. The table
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
| 1 | 6.05811 | 3.6049 | 36.7 | 0.7033 | 8.73335 | 6.49635 | 3.9481 | 4.91546 |
| 2 | 13.53447 | 3.9258 | 15.5 | 5.73038 | 3.70646 | 5.53905 | 4.12049 | 5.69788 |
| 3 | 29.96037 | 5.9 | 7.1 | 8.03038 | 1.40616 | 1.20249 | 12.65643 | 1.5009 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.8684 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 13.6116 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 38.9623 | 2.2 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -24.3905 | 0.15 | air |  |
| 7 | 17.3836 | 1.8 | 1.8061 / 40.92 | element 3 |
| 8 | -314.9651 | d8 | air |  |
| 9 | -24.6323 | 0.5 | 1.816 / 46.62 | element 4 |
| 10 | 12.4982 | 0.9 | air |  |
| 11 | -16.0731 | 0.5 | 1.73 / 16.5 | element 5, asphere |
| 12 | -6.8351 | 0.6 | 1.6935 / 53.21 | element 6, asphere |
| 13 | 113.3352 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 6.1962 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -18.9117 | 0.15 | air | asphere |
| 17 | 11.5005 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -22.0689 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.3037 | d19 | air |  |
| 20 | 9.1414 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | 28.3468 | d21 | air |  |
| 22 | -231.7696 | 0.6 | 2.14352 / 17.77 | element 11 |
| 23 | 15.7331 | 2 | 1.51633 / 64.14 | element 12 |
| 24 | -12.2434 | 0.6 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3197 | 1.0806E-05 | 7.9986E-08 | -9.7084E-10 |
| 11 | -0.2811 | 1.6037E-04 | -1.8892E-05 | 8.0861E-07 |
| 12 | -1 | -1E-04 | 0 | 0 |
| 15 | -0.5926 | -2.0163E-04 | 1.1143E-05 | -2.2744E-07 |
| 16 | -0.761 | 3.2549E-04 | 8.9816E-06 | -2.7426E-07 |
| 20 | -0.7014 | -5.2357E-05 | 8.5324E-06 | -2.7757E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05811 | mm | 0.0242 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50053 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 13.53447 | mm | 0.0541 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50053 | mm | 0.00677 | printed | TABLE-US-00030 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.5 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 29.96037 | mm | 0.12 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50053 | mm | 0.015 | printed | TABLE-US-00030 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.1 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
