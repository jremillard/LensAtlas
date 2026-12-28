# Zoom lens, 11 elements, 15.42 to 58 mm, f/2.06 to 5

- lens: US10634878B2/data-6
- source: US10634878B2
- example: Numerical Data 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.42 to 58
- f_number: 2.06 to 5
- half_field_deg: 38.07 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 7 aspheric surfaces. The focal length is 15.42 to 58 mm at f/2.06
to 5, with a half field of 38.07 to 13.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d16 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.42 | 2.06 | 38.07 | 0.88 | 19.4 | 4.01 | 2.97 | 1.99 | 9.7 | 7.44 |
| 2 | 29.84 | 3 | 24.24 | 10.16 | 9.56 | 1.52 | 4.92 | 2.83 | 19.24 | 5.22 |
| 3 | 58 | 5 | 13.04 | 18.49 | 2.29 | 0.49 | 6.97 | 3.46 | 34.35 | 1.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.404 | 1.4 | 1.92286 / 18.9 | element 1 |
| 2 | 33.168 | 4.14 | 1.804 / 46.6 | element 2 |
| 3 | 125.784 | d3 | air |  |
| 4 | 180.373 | 0.85 | 1.883 / 40.8 | element 3 |
| 5 | 15.819 | 6 | air |  |
| 6 | -106.231 | 1 | 1.59349 / 67 | element 4, asphere |
| 7 | 29.694 | 0.3 | air | asphere |
| 8 | 22.099 | 2.32 | 1.95906 / 17.5 | element 5 |
| 9 | 41.78 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 15.387 | 4.57 | 1.804 / 46.6 | element 6, asphere |
| 12 | -99.467 | 0.2 | air | asphere |
| 13 | 21.029 | 3.11 | 1.883 / 40.8 | element 7 |
| 14 | -65.437 | 0.63 | 2.00069 / 25.5 | element 8 |
| 15 | 11.045 | 3 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 62.396 | 2.64 | 1.804 / 46.6 | element 9 |
| 18 | -20.4 | d18 | air |  |
| 19 | -22.524 | 0.7 | 1.58144 / 40.8 | element 10 |
| 20 | 82.582 | d20 | air | asphere |
| 21 | -63.845 | 3.6 | 1.5316 / 55.8 | element 11, asphere |
| 22 | -19.406 | d22 | air | asphere |
| 23 | infinity | 1.33 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.84971E-05 | 1.59907E-07 | -2.77982E-10 |
| 7 | 0 | -1.34131E-05 | 2.02566E-07 | -1.82008E-10 |
| 11 | 0 | -2.7835E-05 | -2.68313E-09 | 2.42548E-10 |
| 12 | 0 | 2.05164E-05 | 8.89926E-08 | 0 |
| 20 | 0 | 1.54792E-05 | -1.00363E-07 | 4.84189E-10 |
| 21 | 0 | -2.50661E-05 | 3.14979E-08 | 0 |
| 22 | 0 | 2.92133E-05 | -5.12449E-08 | 2.44928E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.42 | mm | 0.0617 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.81 | mm | 0.0352 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 29.84 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.59 | mm | 0.0264 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 58 | mm | 0.232 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.81 | mm | 0.029 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
