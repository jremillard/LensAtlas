# Zoom lens, 8 elements, 14.01 to 40.32 mm, f/3.99 to 6.83

- lens: US8446512B2/example-3
- source: US8446512B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.01 to 40.32
- f_number: 3.99 to 6.83
- half_field_deg: 42.45 to 15.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 8 elements and 2 aspheric surfaces. The focal
length is 14.01 to 40.32 mm at f/3.99 to 6.83, with a half field of 42.45 to 15.17 degrees. The
table gives 3 positions.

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
| 1 | 14.01 | 3.99 | 42.445 | 23.07 | 1.98 | 6.08 |
| 2 | 29.41 | 5.68 | 20.615 | 6.35 | 8.46 | 12.03 |
| 3 | 40.32 | 6.83 | 15.17 | 2 | 13.01 | 14.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.515 | 1 | 1.83481 / 42.71 | element 1 |
| 2 | 12.416 | 4.38 | air |  |
| 3 | -314.149 | 1 | 1.6968 / 55.53 | element 2 |
| 4 | 25.508 | 0.3 | air |  |
| 5 | 17.363 | 2.78 | 1.84666 / 23.78 | element 3 |
| 6 | 43.521 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.758 | 2.52 | 1.8061 / 40.92 | element 4 |
| 9 | 33.63 | 1.08 | 1.7552 / 27.51 | element 5 |
| 10 | 6.041 | 0.5 | air |  |
| 11 | 7.004 | 3.1 | 1.51633 / 64.14 | element 6 |
| 12 | 132.249 | d12 | air | asphere |
| 13 | 218.112 | 1 | 1.52542 / 55.78 | element 7 |
| 14 | 15.042 | d14 | air | asphere |
| 15 | 109.239 | 4.92 | 1.51633 / 64.14 | element 8 |
| 16 | -23.263 | 12.64 | air |  |
| 17 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 4.73945E-04 | 3.09311E-06 | 3.90756E-07 | -4.0191E-09 |
| 14 | 0 | 3.31138E-05 | -5.71483E-07 | 3.0417E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.01 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 29.41 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 40.32 | mm | 0.161 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
