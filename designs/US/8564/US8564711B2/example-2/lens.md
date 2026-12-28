# Zoom lens, 11 elements, 4.55 to 104.69 mm, f/3.03 to 7.12

- lens: US8564711B2/example-2
- source: US8564711B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.55 to 104.69
- f_number: 3.03 to 7.12
- half_field_deg: 44.38 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 9 aspheric surfaces. The focal length is 4.55 to 104.69 mm at
f/3.03 to 7.12, with a half field of 44.38 to 2.09 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.03 | 44.375 | 0.31 | 21.21 | 1.8 | 1.9 | 7.92 |
| 2 | 9.56 | 3.8 | 21.555 | 6.27 | 12.12 | 5.93 | 2.49 | 7.42 |
| 3 | 21.3 | 5.02 | 9.965 | 13.74 | 7.48 | 11.13 | 4.87 | 5.51 |
| 4 | 49.9 | 6.99 | 4.34 | 20 | 4.5 | 14.91 | 9.75 | 3.1 |
| 5 | 104.69 | 7.12 | 2.09 | 26.15 | 1.35 | 12.93 | 12.61 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.931 | 0.9 | 1.834 / 37.16 | element 1 |
| 2 | 20.223 | 0.1 | air |  |
| 3 | 20.002 | 3.65 | 1.497 / 81.54 | element 2 |
| 4 | 332.406 | 0.1 | air |  |
| 5 | 24.19 | 2.41 | 1.497 / 81.54 | element 3 |
| 6 | 180.53 | d6 | air |  |
| 7 | 142.18 | 0.45 | 1.883 / 40.76 | element 4 |
| 8 | 5.638 | 3.27 | air |  |
| 9 | -10.443 | 0.4 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -1896.873 | 0.17 | air | asphere |
| 11 | 40.83 | 1.47 | 1.94595 / 17.98 | element 6 |
| 12 | -26.621 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 6.051 | 2.36 | 1.58313 / 59.38 | element 7, asphere |
| 15 | -260.21 | 1.09 | air | asphere |
| 16 | 15.169 | 0.53 | 1.91082 / 35.25 | element 8 |
| 17 | 3.916 | 2.41 | 1.58313 / 59.38 | element 9 |
| 18 | -57.176 | d18 | air | asphere |
| 19 | -32.754 | 0.4 | 1.5311 / 55.91 | element 10, asphere |
| 20 | 10.593 | d20 | air | asphere |
| 21 | 16.011 | 2.37 | 1.497 / 81.54 | element 11, asphere |
| 22 | -14.463 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 1.34E-04 | -2.22E-06 | -8.39E-07 | -9.98E-09 | 8.07E-10 |
| 10 | 0 | -7.32E-05 | -8.6E-06 | -2.88E-07 | -8.78E-09 | 5.81E-10 |
| 14 | 0 | -2.03E-04 | 5.17E-06 | -1.61E-06 | 1.7E-07 | -3.9E-09 |
| 15 | 0 | 2.3E-04 | 1.22E-05 | -2.57E-06 | 3.54E-07 | -1.08E-08 |
| 18 | 0 | 8.88E-05 | 5.46E-06 | -7.67E-07 | -1.14E-07 | 7.11E-09 |
| 19 | 0 | 4.87E-05 | 2.87E-05 | -5.35E-07 | -2.15E-07 | 1.77E-08 |
| 20 | 0 | 1.67E-04 | 8.83E-06 | 1.85E-06 | -1.45E-07 | -1.78E-09 |
| 21 | 0 | 1.19E-04 | -1.42E-05 | 1.5E-06 | -7.71E-08 | 1.54E-09 |
| 22 | 0 | 2.34E-04 | -2E-05 | 1.71E-06 | -8.32E-08 | 1.65E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.375 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.56 | mm | 0.0382 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 49.9 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 104.69 | mm | 0.419 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
