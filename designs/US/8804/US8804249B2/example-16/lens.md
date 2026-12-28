# Zoom lens, 11 elements, 5.05 to 19.49 mm, f/1.85 to 2.62

- lens: US8804249B2/example-16
- source: US8804249B2
- example: Example 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 19.49
- f_number: 1.85 to 2.62
- half_field_deg: 37.99 to 10.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 5.05 to 19.49 mm at f/1.85 to
2.62, with a half field of 37.99 to 10.94 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 1.85 | 37.995 | 0.3 | 14.17 | 2.6 | 4.91 |
| 2 | 9.5 | 2.19 | 22.515 | 3.32 | 5.69 | 3.97 | 6.73 |
| 3 | 19.49 | 2.62 | 10.935 | 9.28 | 1 | 7.89 | 7.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.779 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 17.411 | 2.61 | 1.72916 / 54.68 | element 2 |
| 3 | 1672.968 | d3 | air |  |
| 4 | 198.06 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 6.616 | 3.44 | air |  |
| 6 | -20.344 | 0.4 | 1.72916 / 54.68 | element 4 |
| 7 | 29.684 | 0.1 | air |  |
| 8 | 15.786 | 1.54 | 1.92286 / 18.9 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 7.373 | 1.82 | 1.7432 / 49.29 | element 6, asphere |
| 12 | -125.121 | 0.1 | air | asphere |
| 13 | 10.127 | 1.48 | 1.883 / 40.76 | element 7 |
| 14 | 140.547 | 0.4 | 1.84666 / 23.78 | element 8 |
| 15 | 5.398 | 1.51 | air |  |
| 16 | -26.519 | 0.4 | 1.72825 / 28.46 | element 9 |
| 17 | 42.093 | 1.21 | 1.7432 / 49.34 | element 10 |
| 18 | -11.553 | d18 | air | asphere |
| 19 | 11.201 | 1.22 | 1.52542 / 55.78 | element 11, asphere |
| 20 | 33.333 | d20 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.6353E-04 | -1.51457E-06 | -4.19498E-08 |
| 12 | 0 | 3.18502E-04 | -2.91289E-06 | 0 |
| 18 | 0 | -1.10803E-04 | 4.21876E-06 | 0 |
| 19 | 0 | -1.77167E-04 | 1.46061E-06 | -2.52604E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 19.49 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
