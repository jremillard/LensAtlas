# Zoom lens, 6 elements, 4.75 to 16.61 mm, f/2.89 to 5.99

- lens: US8081253B2/example-5
- source: US8081253B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.61
- f_number: 2.89 to 5.99
- half_field_deg: 39.49 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 4 aspheric surfaces. The focal length is 4.75 to 16.61 mm at
f/2.89 to 5.99, with a half field of 39.49 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.89 | 39.49 | 13.33 | 2.3 | 3.23 |
| 2 | 7.5 | 3.66 | 25.585 | 7.67 | 5.62 | 2.65 |
| 3 | 16.61 | 5.99 | 11.97 | 1.6 | 14.12 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 363.766 | 0.75 | 1.8061 / 40.92 | element 1 |
| 2 | 6 | 2.04 | air | asphere |
| 3 | 8.428 | 1.28 | 1.92286 / 18.9 | element 2 |
| 4 | 13 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.091 | 1.54 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -13.846 | 0.1 | air | asphere |
| 8 | 5.213 | 1.34 | 1.92286 / 18.9 | element 4 |
| 9 | 2.64 | d9 | air |  |
| 10 | -9.034 | 0.8 | 1.52542 / 55.78 | element 5 |
| 11 | -11 | 0.1 | air |  |
| 12 | -28.356 | 1.69 | 1.52542 / 55.78 | element 6 |
| 13 | -6.084 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.312 | -9.90285E-05 | -3.85629E-06 | 7.70198E-08 | -3.18495E-09 |
| 6 | -1.917 | 7.66948E-04 | -1.21977E-04 | -1.62327E-05 | -6.92312E-06 |
| 7 | 0 | -9.09506E-04 | -1.35015E-05 | -6.43215E-05 | 0 |
| 13 | -3.163 | -6.05348E-04 | 7.34462E-06 | -1.16607E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.49 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 16.61 | mm | 0.0664 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
