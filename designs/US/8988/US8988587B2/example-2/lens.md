# Zoom lens, 9 elements, 2.41 to 9.6 mm, f/1.24 to 2.33

- lens: US8988587B2/example-2
- source: US8988587B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.41 to 9.6
- f_number: 1.24 to 2.33
- half_field_deg: 80 to 17.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.41 to 9.6 mm at f/1.24
to 2.33, with a half field of 80 to 17.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.41 | 1.24 | 80 | 30.23 | 10.76 | 1.49 | 1.6 |
| 2 | 3.33 | 1.38 | 53.34 | 17.97 | 9.5 | 1.45 | 2.89 |
| 3 | 9.6 | 2.33 | 17.86 | 3.06 | 1.18 | 1.57 | 11.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.014 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 15.231 | 3.29 | air |  |
| 3 | 46.04 | 0.95 | 1.883 / 40.8 | element 2 |
| 4 | 10.976 | 4.31 | air |  |
| 5 | 98.784 | 0.75 | 1.834 / 37.2 | element 3 |
| 6 | 17.217 | 1.47 | air |  |
| 7 | 17.88 | 2.65 | 1.95906 / 17.5 | element 4 |
| 8 | 54.904 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 18.858 | 2.01 | 1.75501 / 51.2 | element 5, asphere |
| 11 | 125.396 | 0.23 | air | asphere |
| 12 | 11.87 | 3.46 | 1.63854 / 55.4 | element 6 |
| 13 | -44.791 | d13 | air |  |
| 14 | 16.624 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 7.181 | 1.55 | air |  |
| 16 | 24.543 | 1.71 | 1.57099 / 50.8 | element 8 |
| 17 | -18.011 | d17 | air |  |
| 18 | -33.795 | 0.74 | 1.54814 / 45.8 | element 9 |
| 19 | -24.92 | 1.25 | air |  |
| 20 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 10 | -9.27315 | -4.34075E-06 | -8.7218E-07 | 7.00209E-09 |
| 11 | -688.396 | -3.59278E-06 | -6.86524E-07 | 6.89071E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.41 | mm | 0.00964 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.39 | mm | 0.0256 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 3.33 | mm | 0.0133 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.39 | mm | 0.0256 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 9.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.39 | mm | 0.0256 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
