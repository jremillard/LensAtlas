# Zoom lens, 9 elements, 15.45 to 43.7 mm, f/2.88 to 5.77

- lens: US10634878B2/data-2
- source: US10634878B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.7
- f_number: 2.88 to 5.77
- half_field_deg: 38.02 to 17.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 7 aspheric surfaces. The focal length is 15.45 to 43.7 mm at f/2.88
to 5.77, with a half field of 38.02 to 17.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d7 | d13 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.88 | 38.02 | 21.06 | 2 | 4.84 | 2.65 | 5.63 | 8.23 |
| 2 | 26.1 | 4 | 27.24 | 8.15 | 1.41 | 7.25 | 4.27 | 13.46 | 5.9 |
| 3 | 43.7 | 5.77 | 17.09 | 2.08 | 0.54 | 10.3 | 3.2 | 30.48 | 3.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.177 | 0.85 | 1.95375 / 32.3 | element 1 |
| 2 | 15.48 | 4.33 | air |  |
| 3 | 63.922 | 1.4 | 1.58254 / 59.4 | element 2, asphere |
| 4 | 30.309 | 0.15 | air | asphere |
| 5 | 22.415 | 2.1 | 1.95906 / 17.5 | element 3 |
| 6 | 45.37 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 13.26 | 2.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -252.514 | 1.05 | air | asphere |
| 10 | 19.577 | 2.85 | 2.001 / 29.1 | element 5 |
| 11 | -14.122 | 0.6 | 1.85478 / 24.8 | element 6 |
| 12 | 8.753 | 2 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 1159.801 | 2 | 1.76802 / 49.2 | element 7 |
| 15 | -26.134 | d15 | air | asphere |
| 16 | -28.232 | 0.7 | 1.8061 / 33.3 | element 8 |
| 17 | -111.234 | d17 | air |  |
| 18 | -61.614 | 3.6 | 1.5316 / 55.8 | element 9, asphere |
| 19 | -18.786 | d19 | air | asphere |
| 20 | infinity | 1.33 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.20571E-05 | -1.79053E-07 | 9.94695E-10 | 0 |
| 4 | 0 | -4.32412E-05 | -2.39119E-07 | 1.589E-09 | -2.16213E-12 |
| 8 | 0 | -6.11718E-05 | -4.42878E-07 | -1.42054E-09 | 0 |
| 9 | 0 | 2.38598E-05 | -9.14994E-08 | 0 | 0 |
| 15 | 0 | 5.08822E-06 | -7.86877E-08 | 2.8242E-10 | 0 |
| 18 | 0 | -2.39034E-05 | -6.84167E-08 | 0 | 0 |
| 19 | 0 | 4.25742E-05 | -2.29214E-07 | 4.47635E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 26.1 | mm | 0.104 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.27 | mm | 0.0291 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
