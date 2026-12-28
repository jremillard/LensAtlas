# Zoom lens, 9 elements, 14.47 to 41.64 mm, f/3.96 to 6.83

- lens: US8446512B2/example-1
- source: US8446512B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.47 to 41.64
- f_number: 3.96 to 6.83
- half_field_deg: 41.53 to 14.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 5 aspheric surfaces. The focal
length is 14.47 to 41.64 mm at f/3.96 to 6.83, with a half field of 41.53 to 14.71 degrees. The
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.47 | 3.96 | 41.53 | 23.22 | 1.76 | 3.89 |
| 2 | 30.38 | 5.68 | 20.075 | 5.8 | 9.73 | 8.68 |
| 3 | 41.64 | 6.83 | 14.71 | 1.23 | 15.69 | 10.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 12.208 | 4.9 | air |  |
| 3 | -64.338 | 1 | 1.52542 / 55.78 | element 2 |
| 4 | 29.279 | 0.29 | air | asphere |
| 5 | 20.083 | 3.03 | 1.84666 / 23.78 | element 3 |
| 6 | 74.737 | d6 | air |  |
| 7 | infinity | 1.18 | air | stop |
| 8 | 11.101 | 2.67 | 1.834 / 37.16 | element 4 |
| 9 | 239.15 | 2.87 | 1.7847 / 26.29 | element 5 |
| 10 | 8 | 4.76 | 1.59201 / 67.02 | element 6 |
| 11 | 174.731 | d11 | air | asphere |
| 12 | 62.548 | 1 | 1.52542 / 55.78 | element 7 |
| 13 | 19.677 | 2.1 | air | asphere |
| 14 | -29.389 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -60 | d15 | air |  |
| 16 | 165.536 | 4.01 | 1.52542 / 55.78 | element 9 |
| 17 | -25.234 | 12.64 | air | asphere |
| 18 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.38982E-06 | -8.51671E-08 | 0 |
| 11 | 0 | 2.83295E-04 | 2.1951E-06 | 8.22825E-08 |
| 13 | 0 | -3.63119E-06 | 0 | 0 |
| 14 | 0 | -3.68022E-05 | -5.53193E-08 | 0 |
| 17 | -0.387 | -3.5981E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.47 | mm | 0.0579 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 30.38 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.64 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
