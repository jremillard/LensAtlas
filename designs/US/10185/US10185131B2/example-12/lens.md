# Zoom lens, 7 elements, 14.07 to 36.2 mm, f/3.63 to 5.78

- lens: US10185131B2/example-12
- source: US10185131B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.07 to 36.2
- f_number: 3.63 to 5.78
- half_field_deg: 41.52 to 16.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 14.07 to
36.2 mm at f/3.63 to 5.78, with a half field of 41.52 to 16.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.07 | 3.63 | 41.525 | 16.06 | 15.45 | 2.17 |
| 2 | 16.45 | 4.6 | 35.4 | 11.04 | 16.41 | 2.55 |
| 3 | 36.2 | 5.78 | 16.675 | 0.7 | 12.39 | 20.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.094 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 11.068 | 6.31 | air |  |
| 3 | 99.417 | 0.8 | 1.6935 / 53.21 | element 2 |
| 4 | 26.511 | 0.3 | air | asphere |
| 5 | 14.608 | 2.06 | 1.84666 / 23.78 | element 3 |
| 6 | 23.879 | d6 | air |  |
| 7 | 16.593 | 2.35 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -87.839 | 1 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | -145.11 | 0.5 | 1.90366 / 31.32 | element 5 |
| 11 | 14.609 | 6 | 1.497 / 81.61 | element 6 |
| 12 | -10.567 | d12 | air | asphere |
| 13 | -18.965 | 1 | 1.497 / 81.61 | element 7, asphere |
| 14 | 76.293 | d14 | air | asphere |
| 15 | infinity | 2.6 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 8.47912E-06 | -1.12132E-07 |
| 7 | 0 | -3.30283E-05 | -9.72677E-07 |
| 8 | 0.225 | 8.11974E-05 | -3.81815E-07 |
| 12 | 0 | 2.93225E-05 | 3.85869E-08 |
| 13 | 0 | -2.03079E-04 | -1.12783E-06 |
| 14 | 0 | -1.27285E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.07 | mm | 0.0563 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.525 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 16.45 | mm | 0.0658 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 36.2 | mm | 0.145 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
