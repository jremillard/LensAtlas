# Zoom lens, 12 elements, 5.82 to 92.67 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-6
- source: US11009677B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.82 to 92.67
- f_number: 1.65 to 3.71
- half_field_deg: 34.51 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 12 elements and 3 aspheric surfaces. The focal length is
5.82 to 92.67 mm at f/1.65 to 3.71, with a half field of 34.51 to 2.47 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.82 | 1.65 | 34.51 | 0.6 | 30.03 | 7.05 | 3.2 | 2.37 |
| 2 | 37.58 | 3.3 | 6.08 | 23.98 | 6.65 | 2.49 | 6.92 | 3.21 |
| 3 | 92.67 | 3.71 | 2.47 | 29.83 | 0.8 | 0.6 | 2.87 | 9.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.554 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 31.892 | 6.24 | 1.497 / 81.5 | element 2 |
| 3 | -1430.851 | 0.15 | air |  |
| 4 | 32.623 | 4.08 | 1.83481 / 42.7 | element 3 |
| 5 | 125.937 | d5 | air |  |
| 6 | 93.123 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.582 | 4.25 | air |  |
| 8 | 161.981 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 40.045 | 2.02 | air |  |
| 10 | -25.529 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 54.54 | 0.15 | air |  |
| 12 | 26.867 | 2.14 | 1.95906 / 17.5 | element 7 |
| 13 | -115.524 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.995 | 4.65 | 1.6935 / 53.2 | element 8, asphere |
| 16 | -664.633 | 4.23 | air |  |
| 17 | 8.362 | 0.6 | 1.95906 / 17.5 | element 9 |
| 18 | 5.39 | 3.47 | air |  |
| 19 | 12.333 | 3.3 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -15.714 | d20 | air | asphere |
| 21 | -62.746 | 0.5 | 1.95375 / 32.3 | element 11 |
| 22 | 13.837 | d22 | air |  |
| 23 | 20.647 | 1.89 | 2.001 / 29.1 | element 12 |
| 24 | -43.59 | 3.08 | air |  |
| 25 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.96028 | 1.12763E-04 | -4.29822E-07 | 2.31898E-09 | -2.16112E-11 |
| 19 | 2.0409 | -4.06858E-04 | -3.07141E-06 | -2.94341E-07 | 0 |
| 20 | 0 | -4.64468E-04 | -5.34166E-06 | -1.30014E-07 | -4.26132E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.21 | mm | 0.0248 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.51 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 37.58 | mm | 0.15 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.21 | mm | 0.0248 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.08 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 92.67 | mm | 0.371 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.21 | mm | 0.0463 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.47 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.75582): the printed height is that without distortion.
