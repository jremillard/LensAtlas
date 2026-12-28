# Zoom lens, 8 elements, 14.28 to 41.13 mm, f/3.95 to 6.83

- lens: US8446512B2/example-2
- source: US8446512B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.13
- f_number: 3.95 to 6.83
- half_field_deg: 41.89 to 14.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 8 elements and 2 aspheric surfaces. The focal
length is 14.28 to 41.13 mm at f/3.95 to 6.83, with a half field of 41.89 to 14.89 degrees. The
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
| 1 | 14.28 | 3.95 | 41.89 | 25.01 | 2.19 | 5.82 |
| 2 | 29.99 | 5.67 | 20.265 | 6.74 | 10.22 | 11.16 |
| 3 | 41.13 | 6.83 | 14.89 | 2 | 16.17 | 13.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1 | 1.83481 / 42.71 | element 1 |
| 2 | 13.088 | 5.18 | air |  |
| 3 | -74.52 | 1 | 1.52249 / 59.84 | element 2 |
| 4 | 27.771 | 0.3 | air |  |
| 5 | 19.145 | 2.95 | 1.84666 / 23.78 | element 3 |
| 6 | 45.403 | d6 | air |  |
| 7 | infinity | 1.18 | air | stop |
| 8 | 8.99 | 2.65 | 1.8061 / 40.92 | element 4 |
| 9 | 214.397 | 1.88 | 1.7552 / 27.51 | element 5 |
| 10 | 6.938 | 0.55 | air |  |
| 11 | 7.66 | 3.37 | 1.52542 / 55.78 | element 6 |
| 12 | 52.825 | d12 | air | asphere |
| 13 | 100.508 | 1 | 1.52542 / 55.78 | element 7 |
| 14 | 19.576 | d14 | air | asphere |
| 15 | 886.551 | 4.61 | 1.51633 / 64.14 | element 8 |
| 16 | -21.797 | 12.64 | air |  |
| 17 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 3.93771E-04 | 3.02598E-06 | 1.91578E-07 | -6.16016E-10 |
| 14 | 2.482 | -1.04363E-06 | -5.84697E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.13 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
