# Zoom lens, 8 elements, 14.53 to 41.56 mm, f/3.67 to 5.74

- lens: US10185131B2/example-3
- source: US10185131B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.53 to 41.56
- f_number: 3.67 to 5.74
- half_field_deg: 41.19 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 14.53 to
41.56 mm at f/3.67 to 5.74, with a half field of 41.19 to 14.89 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 14.53 | 3.67 | 41.19 | 18.64 | 4.97 | 3.74 |
| 2 | 24.63 | 4.29 | 24.24 | 6.09 | 5.32 | 9.25 |
| 3 | 41.56 | 5.74 | 14.895 | 0.7 | 2.51 | 24.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.995 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 12.696 | 4.1 | air |  |
| 3 | -42.06 | 0.8 | 1.72916 / 54.68 | element 2 |
| 4 | -95.241 | 0.3 | air |  |
| 5 | 20.768 | 2.18 | 1.84666 / 23.78 | element 3 |
| 6 | 47.496 | d6 | air |  |
| 7 | 10.82 | 3.46 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -57.21 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | -139.774 | 0.8 | 1.90366 / 31.32 | element 5 |
| 11 | 7.933 | 3.72 | 1.497 / 81.61 | element 6 |
| 12 | -13.585 | d12 | air |  |
| 13 | -18.82 | 2.34 | 1.63493 / 23.9 | element 7 |
| 14 | -10.81 | 2.5 | air |  |
| 15 | -8.315 | 1 | 1.53071 / 55.69 | element 8, asphere |
| 16 | -147.917 | d16 | air | asphere |
| 17 | infinity | 4 | 1.51633 / 64.14 |  |
| 18 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | -5.01016E-05 | -6.21902E-08 |
| 8 | 0.225 | 8.77419E-05 | 7.86763E-08 |
| 15 | 0 | -1.34322E-05 | 2.52661E-07 |
| 16 | 0 | 2.4654E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.53 | mm | 0.0581 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.19 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.63 | mm | 0.0985 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.56 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
