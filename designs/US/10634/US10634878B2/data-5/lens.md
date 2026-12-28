# Zoom lens, 11 elements, 15.4 to 58 mm, f/2.06 to 5

- lens: US10634878B2/data-5
- source: US10634878B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.4 to 58
- f_number: 2.06 to 5
- half_field_deg: 38.11 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 15.4 to 58 mm at f/2.06
to 5, with a half field of 38.11 to 13.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.4 | 2.06 | 38.11 | 0.93 | 19.9 | 2.13 | 3.09 | 7.15 | 8.55 |
| 2 | 29.9 | 3.5 | 24.2 | 10.03 | 10 | 0.36 | 4.75 | 18.07 | 6.41 |
| 3 | 58 | 5 | 13.04 | 19.66 | 1.76 | 0.6 | 6.33 | 32.44 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.363 | 1.2 | 1.92286 / 18.9 | element 1 |
| 2 | 39.151 | 4 | 1.804 / 46.6 | element 2 |
| 3 | 565.753 | d3 | air |  |
| 4 | -1047.94 | 0.85 | 1.883 / 40.8 | element 3 |
| 5 | 15.92 | 5.58 | air |  |
| 6 | -116.623 | 1 | 1.59349 / 67 | element 4, asphere |
| 7 | 28.424 | 0.3 | air | asphere |
| 8 | 22.099 | 2.77 | 1.89286 / 20.4 | element 5 |
| 9 | 63.415 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.387 | 4.72 | 1.804 / 46.6 | element 6, asphere |
| 12 | -99.467 | 0.2 | air | asphere |
| 13 | 21.029 | 3 | 1.883 / 40.8 | element 7 |
| 14 | -59.848 | 0.6 | 2.00069 / 25.5 | element 8 |
| 15 | 11.045 | 3 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 41.297 | 2.2 | 1.804 / 46.6 | element 9 |
| 18 | -26.211 | 2.77 | air |  |
| 19 | -73.189 | 0.7 | 1.57501 / 41.5 | element 10 |
| 20 | 24.205 | d20 | air | asphere |
| 21 | -31.505 | 3.2 | 1.5316 / 55.8 | element 11 |
| 22 | -15.599 | d22 | air | asphere |
| 23 | infinity | 1.33 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.70312E-05 | 1.81565E-07 | 3.61239E-11 |
| 7 | 0 | -2.62482E-05 | 2.54496E-07 | -1.73565E-11 |
| 11 | 0 | -3.12027E-05 | 4.12187E-08 | 5.8029E-10 |
| 12 | 0 | 1.75769E-05 | 1.77088E-07 | 0 |
| 20 | 0 | 2.36822E-05 | -2.76179E-08 | 6.96926E-10 |
| 22 | 0 | 7.98026E-05 | -2.19269E-07 | 1.127E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.93 | mm | 0.0397 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 29.9 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.79 | mm | 0.0312 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.58 | mm | 0.029 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 7.75814), `bf_3` (calculated 4.52956): printed BF is the
  sum d22 + plate/n + 0.5; the paraxial focus of the rounded data differs by 0.03-0.05 mm.
