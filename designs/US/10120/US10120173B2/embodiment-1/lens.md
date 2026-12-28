# Zoom lens, 13 elements, 10.6 to 206.68 mm, f/3.61

- lens: US10120173B2/embodiment-1
- source: US10120173B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.6 to 206.68
- f_number: 3.61
- half_field_deg: 36.1 to 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 10.6 to 206.68
mm at f/3.61, with a half field of 36.1 to 2.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.6 | 3.61 | 36.1 | 1.07 | 58.3 | 33.67 | 2.17 | 26.35 |
| 2 | 72.07 | 3.61 | 5.85 | 44.12 | 15.25 | 9.17 | 19.78 | 33.24 |
| 3 | 206.68 | 3.61 | 2.03 | 54.88 | 4.48 | 1.4 | 48.41 | 12.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.771 | 2.43 | 1.88202 / 37.2 | element 1 |
| 2 | 76.326 | 8.5 | 1.497 / 81.5 | element 2 |
| 3 | -554.86 | 0.17 | air |  |
| 4 | 83.963 | 4.95 | 1.497 / 81.5 | element 3 |
| 5 | 471.683 | 0.17 | air |  |
| 6 | 60.944 | 6.4 | 1.497 / 81.5 | element 4 |
| 7 | 338.896 | d7 | air |  |
| 8 | 779.821 | 1.29 | 1.816 / 46.6 | element 5 |
| 9 | 20.025 | 6 | air |  |
| 10 | -409.205 | 1.01 | 1.7552 / 27.5 | element 6 |
| 11 | 51.248 | 4.19 | air |  |
| 12 | -44.288 | 1.38 | 1.76182 / 26.5 | element 7, asphere |
| 13 | 303.515 | 2.19 | air | asphere |
| 14 | 80.056 | 3.72 | 1.95906 / 17.5 | element 8, asphere |
| 15 | -81.66 | d15 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 22.03 | 2.71 | 1.713 / 53.9 | element 9, asphere |
| 18 | 89.912 | 12.28 | air |  |
| 19 | 995.895 | 0.68 | 1.801 / 35 | element 10 |
| 20 | 19.475 | 2.23 | air |  |
| 21 | 30.346 | 3.8 | 1.43875 / 94.9 | element 11, asphere |
| 22 | -44.887 | d22 | air |  |
| 23 | 36.031 | 6.83 | 1.55332 / 71.7 | element 12 |
| 24 | -31.566 | 0.95 | 1.8 / 29.8 | element 13 |
| 25 | -60.832 | d25 | air |  |
| 26 | infinity | 5.41 | 1.51633 / 64.1 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 5.23415 | -3.11189E-07 | 1.59319E-09 | 2.96297E-11 |
| 13 | 218.962 | -8.66971E-06 | -3.38267E-08 | 1.92247E-11 |
| 14 | 16.282 | -1.32117E-06 | -9.87946E-09 | -2.47899E-12 |
| 15 | -1.70303 | 1.62089E-06 | 1.49766E-08 | -5.46582E-12 |
| 17 | -0.251602 | -2.46794E-06 | 8.49427E-10 | -5.03456E-12 |
| 21 | 0.149921 | 3.83415E-07 | 1.35245E-08 | 8.58053E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 30.92 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 7.41 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 72.07 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 37.81 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 206.68 | mm | 0.827 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.95 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
