# Zoom lens, 15 elements, 4.41 to 154 mm, f/1.65 to 4.9

- lens: US10133042B2/data-2
- source: US10133042B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 154
- f_number: 1.65 to 4.9
- half_field_deg: 34.23 to 1.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 4.41 to 154 mm
at f/1.65 to 4.9, with a half field of 34.23 to 1.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 1.65 | 34.23 | 0.6 | 28.76 | 7.43 | 2.64 |
| 2 | 43.36 | 2.94 | 3.96 | 23.37 | 5.99 | 2.28 | 7.78 |
| 3 | 154 | 4.9 | 1.12 | 28.36 | 1 | 9.38 | 0.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.514 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 36.014 | 5.32 | 1.497 / 81.5 | element 2 |
| 3 | 582.599 | 0.1 | air |  |
| 4 | 39.626 | 3.39 | 1.497 / 81.5 | element 3 |
| 5 | 165.433 | 0.1 | air |  |
| 6 | 30.15 | 3.03 | 1.59522 / 67.7 | element 4 |
| 7 | 73.113 | d7 | air |  |
| 8 | 84.826 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.148 | 3.07 | air |  |
| 10 | -19.284 | 0.4 | 1.95375 / 32.3 | element 6 |
| 11 | 62.91 | 0.19 | air |  |
| 12 | 12.659 | 2.69 | 1.95906 / 17.5 | element 7 |
| 13 | -13.79 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 30.488 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 11.41 | 4.42 | 1.85135 / 40.1 | element 9, asphere |
| 17 | -119.01 | 0.2 | air | asphere |
| 18 | 43.557 | 0.8 | 2.001 / 29.1 | element 10 |
| 19 | 10.352 | 1.98 | air |  |
| 20 | 89.298 | 1.98 | 1.497 / 81.5 | element 11 |
| 21 | -25.767 | d21 | air |  |
| 22 | 11.347 | 3.38 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -12.686 | 0.5 | 1.94595 / 18 | element 13 |
| 24 | -17.298 | d24 | air |  |
| 25 | 117.959 | 0.5 | 1.883 / 40.8 | element 14 |
| 26 | 7.495 | 1.43 | air |  |
| 27 | infinity | 10.5 | 1.95375 / 32.3 |  |
| 28 | infinity | 0.3 | air |  |
| 29 | 13.143 | 1.95 | 1.6968 / 55.5 | element 15 |
| 30 | -22.172 | 4 | air |  |
| 31 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.570653 | -1.19024E-05 | -5.25474E-08 | 1.89021E-09 |
| 17 | -276.204 | 5.71529E-06 | 1.42548E-07 | 0 |
| 22 | -1.66727 | 2.80706E-05 | -4.99735E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.23 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 43.36 | mm | 0.173 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.96 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 154 | mm | 0.616 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.75 | mm | 0.077 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.12 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.81447), `ih_3` (calculated 3.06912): the printed height
  is that without distortion.
