# Zoom lens, 13 elements, 6.18 to 121.64 mm, f/2.06 to 4.12

- lens: US11314065B2/example-4
- source: US11314065B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 121.64
- f_number: 2.06 to 4.12
- half_field_deg: 36.1 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 6.18 to 121.64 mm at f/2.06 to 4.12, with a
half field of 36.1 to 2.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.06 | 36.1 | 1.33 | 38.93 | 12.92 | 11.86 | 1.56 | 10.65 |
| 2 | 36.34 | 3.5 | 7.11 | 27.47 | 12.8 | 1.4 | 4.22 | 13.55 | 17.82 |
| 3 | 121.64 | 4.12 | 2.1 | 38.67 | 1.6 | 1.4 | 1.84 | 25.46 | 8.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.049 | 1.41 | 1.90366 / 31.3 | element 1 |
| 2 | 38.941 | 6.12 | 1.497 / 81.5 | element 2 |
| 3 | -295.843 | 0.17 | air |  |
| 4 | 36.416 | 3.83 | 1.497 / 81.5 | element 3 |
| 5 | 189.824 | d5 | air |  |
| 6 | -242.316 | 0.76 | 1.83481 / 42.7 | element 4 |
| 7 | 11.487 | 5.22 | air |  |
| 8 | -24.26 | 2.23 | 1.963 / 24.1 | element 5 |
| 9 | -13.676 | 0.62 | 1.804 / 46.5 | element 6 |
| 10 | 66.385 | 0.17 | air |  |
| 11 | 27.28 | 1.85 | 1.963 / 24.1 | element 7 |
| 12 | 123.907 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 11.895 | 5.8 | 1.55332 / 71.7 | element 8, asphere |
| 15 | -64.584 | 1.51 | air | asphere |
| 16 | 23.255 | 1.17 | 1.69895 / 30.1 | element 9 |
| 17 | 9.934 | d17 | air |  |
| 18 | 23.741 | 1.35 | 1.48749 / 70.2 | element 10 |
| 19 | 208.387 | d19 | air |  |
| 20 | 20.064 | 1.77 | 1.60311 / 60.6 | element 11 |
| 21 | -834.502 | 0.39 | air |  |
| 22 | -45.052 | 0.6 | 1.60342 / 38 | element 12 |
| 23 | 16.327 | 1.93 | air |  |
| 24 | 17.162 | 2.96 | 1.48749 / 70.2 | element 13 |
| 25 | -30.77 | d25 | air |  |
| 26 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | -0.474092 | -1.81897E-05 |
| 15 | 0 | 2.30026E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.26 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 3.93 | mm | 0.0786 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 36.34 | mm | 0.145 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.42 | mm | 0.0777 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 121.64 | mm | 0.487 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.9 | mm | 0.0608 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
