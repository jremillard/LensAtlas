# Zoom lens, 11 elements, 4.37 to 88 mm, f/3.6 to 7.1

- lens: US9599800B2/embodiment-4
- source: US9599800B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 88
- f_number: 3.6 to 7.1
- half_field_deg: 37 to 2.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.37 to 88 mm
at f/3.6 to 7.1, with a half field of 37 to 2.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 3.6 | 37 | 0.16 | 16.76 | 6.34 | 2.23 |
| 2 | 10.56 | 4.69 | 20.16 | 8.62 | 7.13 | 7.37 | 7.36 |
| 3 | 88 | 7.1 | 2.52 | 38.9 | 1.95 | 21.35 | 2.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.603 | 0.82 | 2.001 / 29.1 | element 1 |
| 2 | 23.724 | 4.67 | 1.497 / 81.5 | element 2 |
| 3 | 106.832 | 0.05 | air |  |
| 4 | 25.602 | 3.92 | 1.65858 / 43.2 | element 3 |
| 5 | 99.892 | d5 | air |  |
| 6 | 157.224 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 5.803 | 2.74 | air | asphere |
| 8 | -17.703 | 0.3 | 1.83481 / 42.7 | element 5 |
| 9 | 23.92 | 0.17 | air |  |
| 10 | 12.174 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 101.566 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 6.6 | 1.6 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -14.514 | 0.05 | air | asphere |
| 15 | 5.075 | 1.4 | 1.51823 / 58.9 | element 8 |
| 16 | 29.801 | 0.3 | 2.001 / 29.1 | element 9 |
| 17 | 4.146 | 1 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 10.887 | 2.17 | 1.5316 / 55.8 | element 10 |
| 20 | -20.832 | 0.05 | air |  |
| 21 | -23.885 | 0.35 | 1.92286 / 18.9 | element 11 |
| 22 | -69.304 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -15323.5 | -1.06261E-04 | 2.70933E-05 | -4.21559E-07 | 2.04092E-10 |
| 7 | 0.0933274 | -5.23477E-04 | 1.11719E-04 | -6.50643E-06 | 3.57126E-07 |
| 13 | 1.23797 | -1.31907E-03 | 1.66317E-05 | -7.61898E-06 | -5.41705E-07 |
| 14 | 13.6548 | 4.52502E-04 | 8.82187E-05 | -1.29707E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.56 | mm | 0.0422 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.52 | mm | 0.0341 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.85 | mm | 0.044 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
