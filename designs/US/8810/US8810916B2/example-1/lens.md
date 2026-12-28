# Zoom lens, 8 elements, 8.29 to 24.45 mm, f/4.38 to 6.96

- lens: US8810916B2/example-1
- source: US8810916B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.29 to 24.45
- f_number: 4.38 to 6.96
- half_field_deg: 37.47 to 12.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 8 elements and 4
aspheric surfaces. The focal length is 8.29 to 24.45 mm at f/4.38 to 6.96, with a half field of
37.47 to 12.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 8.29 | 4.38 | 37.465 | 15.33 | 1.1 | 2.81 |
| 2 | 14.24 | 5.59 | 21.61 | 7.4 | 3.43 | 8.41 |
| 3 | 24.45 | 6.96 | 12.425 | 1.1 | 15.13 | 3.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.436 | 0.7 | 1.72916 / 54.68 | element 1 |
| 2 | 6.764 | 2.29 | air |  |
| 3 | -34.065 | 0.7 | 1.816 / 46.62 | element 2 |
| 4 | 14.728 | 0.3 | air |  |
| 5 | 12.124 | 3.31 | 1.78472 / 25.68 | element 3 |
| 6 | -310.742 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.831 | 3.31 | 1.48749 / 70.23 | element 4 |
| 9 | -17.364 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | -222.131 | 0.84 | air |  |
| 11 | -14.635 | 1.38 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -7.214 | d12 | air | asphere |
| 13 | -910.702 | 0.7 | 1.51633 / 64.14 | element 7, asphere |
| 14 | 20.976 | d14 | air | asphere |
| 15 | -39.765 | 0.99 | 1.51823 / 58.9 | element 8 |
| 16 | -23.239 | 16.21 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -1.67789E-03 | -2.4804E-05 |
| 12 | 0 | -8.02769E-04 | -1.04031E-05 |
| 13 | 0 | 6.77098E-05 | 0 |
| 14 | 0 | 1.64214E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.29 | mm | 0.0332 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.465 deg, position 1 | 5.4 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.24 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.45 | mm | 0.0978 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
