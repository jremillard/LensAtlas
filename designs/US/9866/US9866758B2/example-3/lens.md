# Zoom lens, 15 elements, 3.5 to 290 mm, f/3.5 to 8

- lens: US9866758B2/example-3
- source: US9866758B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 290
- f_number: 3.5 to 8
- half_field_deg: 41.52 to 0.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 4 aspheric surfaces. The focal length is 3.5 to 290 mm
at f/3.5 to 8, with a half field of 41.52 to 0.77 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d16 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.5 | 3.5 | 41.52 | 0.75 | 26.69 | 20.18 | 2.85 | 5.24 | 6.76 |
| 2 | 12.09 | 4.5 | 17.77 | 7.5 | 9.8 | 5.24 | 5.22 | 14.92 | 13.91 |
| 3 | 290 | 8 | 0.77 | 78.02 | 0.4 | 0.2 | 10.06 | 32.44 | 3.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.576 | 1.45 | 1.83481 / 42.7 | element 1 |
| 2 | 53.078 | 6.5 | 1.43875 / 94.9 | element 2 |
| 3 | -196.899 | 0.05 | air |  |
| 4 | 46.003 | 4 | 1.43875 / 94.9 | element 3 |
| 5 | 191.187 | d5 | air |  |
| 6 | 400.145 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 8.633 | 2.84 | air |  |
| 8 | 26.884 | 0.6 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 17.086 | 2.27 | air | asphere |
| 10 | -45.837 | 0.6 | 2.001 / 29.1 | element 6 |
| 11 | 45.837 | 0.1 | air |  |
| 12 | 20.287 | 2.45 | 1.95906 / 17.5 | element 7 |
| 13 | -72.089 | 0.32 | air |  |
| 14 | -38.223 | 0.5 | 1.883 / 40.8 | element 8 |
| 15 | -101.244 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.106 | 4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -37.38 | 0.17 | air | asphere |
| 19 | 27.733 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 10.636 | 0.3 | air |  |
| 21 | 12.372 | 0.6 | 2.001 / 29.1 | element 11 |
| 22 | 9.073 | 3.45 | 1.497 / 81.5 | element 12 |
| 23 | -60.15 | d23 | air |  |
| 24 | 28.193 | 0.7 | 1.48749 / 70.2 | element 13 |
| 25 | 13.443 | d25 | air |  |
| 26 | 21.778 | 2.45 | 1.883 / 40.8 | element 14 |
| 27 | -25.013 | 0.5 | 2.00069 / 25.5 | element 15 |
| 28 | 134.662 | d28 | air |  |
| 29 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 9.56498E-05 | -1.09325E-06 | 2.80584E-08 |
| 9 | 0 | 7.34613E-05 | -1.60912E-06 | 3.0154E-08 |
| 17 | -0.998896 | 2.46537E-06 | 1.08585E-06 | 4.55958E-09 |
| 18 | 0 | 2.92779E-05 | 1.46765E-06 | -4.15789E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.28 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.09 | mm | 0.0484 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.44 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.48 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
