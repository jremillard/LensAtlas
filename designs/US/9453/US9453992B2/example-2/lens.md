# Zoom lens, 17 elements, 3.81 to 315.64 mm, f/3.3 to 7.5

- lens: US9453992B2/example-2
- source: US9453992B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.81 to 315.64
- f_number: 3.3 to 7.5
- half_field_deg: 39.86 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 17 elements and 2 aspheric surfaces. The focal length is 3.81 to 315.64 mm at f/3.3 to
7.5, with a half field of 39.86 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d25 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.81 | 3.3 | 39.86 | 0.75 | 31.12 | 15.93 | 2.96 | 3.96 | 9.47 |
| 2 | 34.27 | 4.99 | 6.45 | 38.9 | 8.27 | 1.78 | 3.01 | 5.24 | 26.88 |
| 3 | 315.64 | 7.5 | 0.7 | 61.24 | -0 | 0.28 | 0.94 | 30.74 | 2.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.242 | 1.45 | 1.883 / 40.8 | element 1 |
| 2 | 52.632 | 5.67 | 1.43875 / 94.9 | element 2 |
| 3 | 374.978 | 0.05 | air |  |
| 4 | 60.709 | 3.5 | 1.43875 / 94.9 | element 3 |
| 5 | 188.403 | 0.05 | air |  |
| 6 | 70.616 | 3.25 | 1.43875 / 94.9 | element 4 |
| 7 | 292.126 | 0 | air |  |
| 8 | 66.665 | 2.95 | 1.43875 / 94.9 | element 5 |
| 9 | 194.81 | d9 | air |  |
| 10 | 121.114 | 0.75 | 1.883 / 40.8 | element 6 |
| 11 | 8.146 | 3.86 | air |  |
| 12 | 70.807 | 0.6 | 1.804 / 46.6 | element 7 |
| 13 | 18.799 | 1.91 | air |  |
| 14 | -34.232 | 0.6 | 1.91082 / 35.3 | element 8 |
| 15 | 62.307 | 0.1 | air |  |
| 16 | 20.409 | 1.95 | 1.95906 / 17.5 | element 9 |
| 17 | -211.617 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 11.062 | 2.1 | 1.55332 / 71.7 | element 10, asphere |
| 20 | -221.352 | 1.86 | air | asphere |
| 21 | 14.687 | 0.6 | 1.804 / 46.6 | element 11 |
| 22 | 10.71 | 0.51 | air |  |
| 23 | 20.607 | 0.6 | 2.0033 / 28.3 | element 12 |
| 24 | 12.223 | 2.25 | 1.497 / 81.5 | element 13 |
| 25 | -18.378 | d25 | air |  |
| 26 | 95.421 | 0.5 | 1.7859 / 44.2 | element 14 |
| 27 | 11 | 1.15 | 1.69895 / 30.1 | element 15 |
| 28 | 16.611 | d28 | air |  |
| 29 | 20.587 | 2.15 | 1.51823 / 58.9 | element 16 |
| 30 | -17.475 | 0.5 | 2.00069 / 25.5 | element 17 |
| 31 | -25.57 | d31 | air |  |
| 32 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 19 | -2.96314 | 2.23947E-04 | 3.38003E-06 |
| 20 | 0 | 1.01382E-04 | 4.61135E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.81 | mm | 0.0152 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34.27 | mm | 0.137 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.91 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 315.64 | mm | 1.26 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.13 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
