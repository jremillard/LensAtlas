# Zoom lens, 14 elements, 3.93 to 153.51 mm, f/1.65 to 4.9

- lens: US10338359B2/data-4
- source: US10338359B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.93 to 153.51
- f_number: 1.65 to 4.9
- half_field_deg: 40.4 to 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 3.93 to 153.51 mm at
f/1.65 to 4.9, with a half field of 40.4 to 1.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.93 | 1.65 | 40.4 | 0.6 | 30.23 | 5.89 | 3.79 | 2.69 |
| 2 | 38.53 | 3 | 4.69 | 24.73 | 6.1 | 1.69 | 8.22 | 2.46 |
| 3 | 153.51 | 4.9 | 1.2 | 30.03 | 0.8 | 0.6 | 1.9 | 9.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.576 | 1.3 | 1.85478 / 24.8 | element 1 |
| 2 | 37.07 | 4.95 | 1.497 / 81.5 | element 2 |
| 3 | 252.281 | 0.15 | air |  |
| 4 | 41.949 | 2.92 | 1.59522 / 67.7 | element 3 |
| 5 | 151.204 | 0.1 | air |  |
| 6 | 30.883 | 3.01 | 1.59522 / 67.7 | element 4 |
| 7 | 75.09 | d7 | air |  |
| 8 | 83.213 | 0.6 | 1.95375 / 32.3 | element 5 |
| 9 | 7.196 | 2.77 | air |  |
| 10 | 34.663 | 0.5 | 1.804 / 46.6 | element 6 |
| 11 | 12.136 | 2.33 | air |  |
| 12 | -18.151 | 0.5 | 1.7725 / 49.6 | element 7 |
| 13 | 57.022 | 0.1 | air |  |
| 14 | 20.195 | 2.03 | 1.95906 / 17.5 | element 8 |
| 15 | -58.079 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 12.268 | 3.27 | 1.7645 / 49.1 | element 9, asphere |
| 18 | 162.077 | 5.16 | air |  |
| 19 | 21.45 | 0.45 | 2.001 / 29.1 | element 10 |
| 20 | 6.779 | 3.06 | 1.497 / 81.5 | element 11 |
| 21 | 32.75 | 1.11 | air |  |
| 22 | 8.568 | 3.25 | 1.497 / 81.5 | element 12, asphere |
| 23 | -16.698 | d23 | air | asphere |
| 24 | -97.247 | 0.4 | 1.95375 / 32.3 | element 13 |
| 25 | 8.073 | d25 | air |  |
| 26 | 14.299 | 2.14 | 1.76182 / 26.5 | element 14 |
| 27 | -19.21 | 2.29 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 |  |
| 29 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.875166 | 1.75023E-05 | -1.02628E-08 | -8.89143E-10 | 7.90532E-12 |
| 22 | 0.343978 | -2.9673E-04 | -5.98295E-06 | 6.36801E-08 | -2.77317E-09 |
| 23 | 1.54412 | 9.10712E-05 | -5.62864E-06 | 1.81095E-07 | -3.72419E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.93 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 38.53 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.11 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 153.51 | mm | 0.614 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.11 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
