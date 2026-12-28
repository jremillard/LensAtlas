# Zoom lens, 14 elements, 6.053 to 29.958 mm, f/4.04 to 6.03

- lens: US8018659B2/example-15
- source: US8018659B2
- example: Numerical Example 15, TABLE-US-00058 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.053 to 29.958
- f_number: 4.04 to 6.03
- half_field_deg: 38.4 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 9 aspheric surfaces. The focal
length is 6.053 to 29.958 mm at f/4.04 to 6.03, with a half field of 38.4 to 7.2 degrees. The table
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

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05277 | 4.0425 | 38.4 | 0.59649 | 8.84912 | 7.14286 | 3.54736 | 5.34215 |
| 2 | 13.5339 | 4.5176 | 16 | 5.36101 | 4.0968 | 4.6441 | 4.87106 | 6.51258 |
| 3 | 29.95828 | 6.0291 | 7.2 | 8.15085 | 1.29474 | 0.69974 | 13.83328 | 1.49937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.8861 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 10.4019 | 2 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 43.1266 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 6 | 23.3838 | 2.4 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -29.3975 | 0.15 | air | asphere |
| 8 | 19.1461 | 1.8 | 1.8061 / 40.92 | element 4 |
| 9 | -118.3339 | d9 | air |  |
| 10 | -33.0995 | 0.5 | 1.816 / 46.62 | element 5 |
| 11 | 11.0007 | 0.9 | air |  |
| 12 | -14.1728 | 0.6 | 1.6935 / 53.21 | element 6, asphere |
| 13 | 8.6979 | 0.5 | 1.73 / 16.5 | element 7, asphere |
| 14 | 41.5907 | d14 | air | asphere |
| 15 | infinity | 0.7 | air | stop |
| 16 | 23.2704 | 1 | 1.58913 / 61.14 | element 8 |
| 17 | -39.5668 | d17 | air |  |
| 18 | 9.3228 | 2.5 | 1.83481 / 42.71 | element 9, asphere |
| 19 | -35.2849 | 0.15 | air | asphere |
| 20 | 16.5137 | 1.6 | 1.6968 / 55.53 | element 10 |
| 21 | -18.9795 | 0.5 | 2.00069 / 25.46 | element 11 |
| 22 | 7.8715 | d22 | air |  |
| 23 | 11.9382 | 1.6 | 1.5254 / 56.25 | element 12, asphere |
| 24 | -81.9589 | d24 | air |  |
| 25 | -7.8192 | 0.6 | 2.14352 / 17.77 | element 13 |
| 26 | -15.1015 | 2 | 1.51633 / 64.14 | element 14 |
| 27 | -7.1048 | 0.6 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3198 | 7.0812E-05 | -3.7266E-06 | 5.5289E-08 |
| 6 | 0.0895 | -1.2037E-04 | 9.9952E-06 | -2.5704E-07 |
| 7 | -0.06 | 9.3083E-06 | -8.5596E-07 | -1.1449E-08 |
| 12 | -0.318 | 1.0698E-03 | -1.4595E-04 | 7.019E-06 |
| 13 | -1 | 2E-04 | 0 | 0 |
| 14 | 2.4959 | 7.8292E-04 | -1.1366E-04 | 6.5409E-06 |
| 18 | -0.5894 | 7.7905E-05 | 1.1782E-05 | -2.0278E-07 |
| 19 | -0.7348 | 2.8188E-04 | 9.8333E-06 | -1.0652E-07 |
| 23 | -0.6984 | -1.3174E-05 | 9.8051E-06 | -2.7387E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05277 | mm | 0.0242 | printed | TABLE-US-00058 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80017 | mm | 0.006 | printed | TABLE-US-00058 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00058 or the text next to it |
| f_2 | focal length | position 2 | 13.5339 | mm | 0.0541 | printed | TABLE-US-00058 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.80017 | mm | 0.00677 | printed | TABLE-US-00058 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00058 or the text next to it |
| f_3 | focal length | position 3 | 29.95828 | mm | 0.12 | printed | TABLE-US-00058 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.80017 | mm | 0.015 | printed | TABLE-US-00058 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00058 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 4.08148): the printed height may be that of the image
  sensor, or a rounded field angle.
