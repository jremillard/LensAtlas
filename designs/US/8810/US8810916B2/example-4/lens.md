# Zoom lens, 10 elements, 7.55 to 36.86 mm, f/4.14 to 6.24

- lens: US8810916B2/example-4
- source: US8810916B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.55 to 36.86
- f_number: 4.14 to 6.24
- half_field_deg: 39.41 to 7.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 10 elements and
3 aspheric surfaces. The focal length is 7.55 to 36.86 mm at f/4.14 to 6.24, with a half field of
39.41 to 7.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.55 | 4.14 | 39.405 | 0.32 | 5.67 | 10.4 | 0.63 | 3.6 |
| 2 | 17.41 | 5.02 | 16.7 | 5.58 | 1.85 | 5.55 | 5.95 | 1.69 |
| 3 | 36.86 | 6.24 | 7.98 | 10.34 | 0.53 | 0.32 | 7.75 | 1.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.481 | 0.69 | 1.94595 / 17.98 | element 1 |
| 2 | 13.976 | 1.87 | 1.7432 / 49.34 | element 2 |
| 3 | -141.589 | d3 | air | asphere |
| 4 | -245.957 | 0.63 | 2.00272 / 19.32 | element 3 |
| 5 | 6.867 | 1.63 | air |  |
| 6 | -14.601 | 0.63 | 1.79952 / 42.22 | element 4 |
| 7 | 5.055 | 1.68 | 1.94595 / 17.98 | element 5 |
| 8 | 43.922 | d8 | air |  |
| 9 | infinity | 0.63 | air | stop |
| 10 | 20.812 | 0.97 | 1.62263 / 58.16 | element 6, asphere |
| 11 | -24.737 | d11 | air |  |
| 12 | 14.613 | 2.93 | 1.497 / 81.54 | element 7, asphere |
| 13 | -6.336 | 1.38 | 1.883 / 40.76 | element 8 |
| 14 | -9.064 | d14 | air |  |
| 15 | -1468.568 | 0.63 | 1.84666 / 23.78 | element 9 |
| 16 | 11.751 | d16 | air |  |
| 17 | 31.674 | 1.92 | 1.883 / 40.76 | element 10 |
| 18 | -24.716 | 15.62 | air |  |
| 19 | infinity | 1.13 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.82437E-05 | -3.38346E-08 |
| 10 | -0.984 | -1.2993E-04 | -7.2321E-06 |
| 12 | 0 | -2.15959E-04 | 1.97863E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.55 | mm | 0.0302 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.405 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.41 | mm | 0.0696 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 36.86 | mm | 0.147 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
