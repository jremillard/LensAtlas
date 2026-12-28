# Zoom lens, 8 elements, 14.35 to 40.95 mm, f/3.64 to 5.82

- lens: US9602733B2/example-11
- source: US9602733B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.35 to 40.95
- f_number: 3.64 to 5.82
- half_field_deg: 41.78 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length
is 14.35 to 40.95 mm at f/3.64 to 5.82, with a half field of 41.78 to 14.8 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 14.35 | 3.64 | 41.78 | 18.94 | 3.05 | 4 |
| 2 | 24.24 | 4.45 | 24.005 | 6.38 | 7.63 | 5.51 |
| 3 | 40.95 | 5.82 | 14.8 | 0.6 | 11.46 | 15.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.872 | 0.8 | 1.854 / 40.39 | element 1, asphere |
| 2 | 14.575 | 3.5 | air | asphere |
| 3 | 28.865 | 1.5 | 1.94595 / 17.98 | element 2 |
| 4 | 88.726 | d4 | air |  |
| 5 | 10.928 | 2.02 | 1.76802 / 49.24 | element 3, asphere |
| 6 | 28.839 | 1 | air |  |
| 7 | infinity | 2.01 | air | stop |
| 8 | 19.878 | 2.01 | 1.76802 / 49.24 | element 4, asphere |
| 9 | -166.884 | 0.6 | 1.8 / 29.84 | element 5 |
| 10 | 8.353 | 3.01 | 1.58913 / 61.14 | element 6 |
| 11 | -59.731 | d11 | air |  |
| 12 | -97.435 | 0.4 | 1.58313 / 59.38 | element 7 |
| 13 | 14.552 | d13 | air | asphere |
| 14 | -1686.356 | 3.3 | 1.76802 / 49.24 | element 8 |
| 15 | -25.233 | 12 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.6459E-05 | -9.65472E-08 | -7.99425E-11 |
| 2 | 0 | -1.27577E-05 | 2.22192E-07 | -3.29968E-09 |
| 5 | 0 | 1.09704E-05 | 6.44001E-07 | 3.49708E-09 |
| 8 | 0 | -1.54512E-04 | -1.80912E-06 | -2.03039E-08 |
| 13 | 0 | 7.54296E-05 | -9.52666E-07 | 0 |
| 15 | 0 | 2.58189E-06 | -3.97178E-08 | 1.56159E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.78 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 24.24 | mm | 0.097 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 40.95 | mm | 0.164 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
