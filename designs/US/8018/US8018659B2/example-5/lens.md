# Zoom lens, 14 elements, 5.005 to 24.993 mm, f/3.63 to 5.9

- lens: US8018659B2/example-5
- source: US8018659B2
- example: Numerical Example 5, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.005 to 24.993
- f_number: 3.63 to 5.9
- half_field_deg: 43.4 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 9 aspheric surfaces. The focal
length is 5.005 to 24.993 mm at f/3.63 to 5.9, with a half field of 43.4 to 8.6 degrees. The table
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

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00516 | 3.6331 | 43.4 | 0.79553 | 8.47749 | 6.09817 | 3.1829 | 4.37407 |
| 2 | 11.17413 | 3.951 | 19 | 5.59358 | 3.69199 | 5.31356 | 2.9804 | 5.3152 |
| 3 | 24.99304 | 5.9 | 8.6 | 7.88345 | 1.3896 | 1.19254 | 10.95933 | 1.5035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8438 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 11.8544 | 2.8 | air | asphere |
| 3 | -29.7268 | 9.8 | 2.14352 / 17.77 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.3005 | 2.7 | 1.7552 / 27.51 | element 3 |
| 6 | -47.1388 | 0.15 | air |  |
| 7 | 13.0396 | 3 | 1.8061 / 40.92 | element 4, asphere |
| 8 | -36.7988 | 0.1 | 1.67 / 19.3 | element 5, asphere |
| 9 | 91.5078 | d9 | air | asphere |
| 10 | -78.7741 | 0.5 | 1.83481 / 42.71 | element 6 |
| 11 | 10.2672 | 1.1 | air | asphere |
| 12 | -14.0949 | 0.5 | 1.72916 / 54.68 | element 7 |
| 13 | 8.2918 | 1.3 | 1.94595 / 17.98 | element 8 |
| 14 | 27.254 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 7.6801 | 3.9828 | 1.83481 / 42.71 | element 9, asphere |
| 17 | -64.274 | 0.15 | air | asphere |
| 18 | 8.2756 | 2.1 | 1.6968 / 55.53 | element 10 |
| 19 | -14.4365 | 0.5 | 2.00069 / 25.46 | element 11 |
| 20 | 5.9078 | d20 | air |  |
| 21 | 8.7416 | 1.5 | 1.5254 / 56.25 | element 12, asphere |
| 22 | 24.6527 | d22 | air |  |
| 23 | 81.082 | 0.6 | 2.14352 / 17.77 | element 13 |
| 24 | 10.8703 | 3.1 | 1.48749 / 70.23 | element 14 |
| 25 | -8.3023 | 0.6 | air | asphere |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.4999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.0498 | -1.3925E-04 | 2.8042E-07 | -1.1379E-08 |
| 7 | 0.0272 | -5.4638E-05 | 1.9698E-06 | -1.6771E-08 |
| 8 | 0.0936 | -1.122E-04 | 1.6578E-06 | 8.9828E-08 |
| 9 | 0.5504 | 1.1911E-04 | 4.691E-06 | -9.1582E-08 |
| 11 | -0.8331 | 2.2507E-04 | -7.1701E-07 | 1.4359E-06 |
| 16 | -0.5705 | 2.6285E-04 | 1.6592E-05 | -1.1215E-07 |
| 17 | -0.7197 | 6.4343E-04 | 2.192E-05 | 8.2869E-07 |
| 21 | -0.7247 | -3.417E-04 | 1.6958E-05 | -1.9597E-06 |
| 25 | 0.0433 | -9.4693E-04 | 9.5646E-05 | -4.1316E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00516 | mm | 0.02 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49986 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.4 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 11.17413 | mm | 0.0447 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.49986 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.0 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 24.99304 | mm | 0.1 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49986 | mm | 0.0125 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.6 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.537468): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.537.
