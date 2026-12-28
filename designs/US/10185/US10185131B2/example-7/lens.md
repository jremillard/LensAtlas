# Zoom lens, 9 elements, 14.28 to 41.23 mm, f/3.62 to 6.05

- lens: US10185131B2/example-7
- source: US10185131B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.23
- f_number: 3.62 to 6.05
- half_field_deg: 41.68 to 15.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 14.28 to
41.23 mm at f/3.62 to 6.05, with a half field of 41.68 to 15.07 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.62 | 41.68 | 15.85 | 5.08 | 2.18 |
| 2 | 24.26 | 4.75 | 25.09 | 6.4 | 3.86 | 9.88 |
| 3 | 41.23 | 6.05 | 15.075 | 0.7 | 2.75 | 22.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 12.636 | 4.54 | air |  |
| 3 | -29.146 | 0.8 | 1.91082 / 35.25 | element 2 |
| 4 | -64.993 | 0.3 | air |  |
| 5 | 23.143 | 1.93 | 1.92286 / 18.9 | element 3 |
| 6 | 45.612 | d6 | air |  |
| 7 | 10.8 | 3.31 | 1.58313 / 59.38 | element 4, asphere |
| 8 | -35.588 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 14.449 | 1.59 | 1.55332 / 71.68 | element 5 |
| 11 | -34.089 | 1.01 | 1.90366 / 31.32 | element 6 |
| 12 | 11.691 | 1.5 | air |  |
| 13 | -30.368 | 1.44 | 1.58313 / 59.38 | element 7 |
| 14 | -9.367 | d14 | air | asphere |
| 15 | -18.814 | 2 | 1.63493 / 23.9 | element 8, asphere |
| 16 | -12 | 2.5 | air |  |
| 17 | -9 | 1 | 1.53071 / 55.69 | element 9 |
| 18 | -542.769 | d18 | air | asphere |
| 19 | infinity | 4 | 1.51633 / 64.14 |  |
| 20 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -2.544 | 1.76956E-04 | -3.66344E-07 |
| 8 | 0 | 1.25692E-04 | 0 |
| 14 | 0 | 1.00086E-04 | 1.40362E-07 |
| 15 | 0 | -1.72491E-05 | -1.12951E-06 |
| 18 | 0 | -1.14712E-04 | 1.20103E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.68 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.26 | mm | 0.097 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 41.23 | mm | 0.165 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
