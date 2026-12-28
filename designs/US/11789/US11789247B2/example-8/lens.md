# Zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63

- lens: US11789247B2/example-8
- source: US11789247B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.7
- f_number: 2.88 to 4.63
- half_field_deg: 47.2 to 24.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 6 to 17.7 mm at f/2.88 to 4.63, with a half
field of 47.2 to 24.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 47.2 | 14.37 | 1.36 | 2.01 | 1.44 | 1.6 |
| 2 | 9.6 | 3.55 | 37.83 | 7.35 | 1.06 | 3.97 | 4.26 | 2.15 |
| 3 | 17.7 | 4.63 | 24.03 | 1.98 | 1 | 8.32 | 11.65 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.097 | 0.9 | 2.001 / 29.1 | element 1 |
| 2 | 8.532 | 2.01 | air |  |
| 3 | 33.98 | 0.85 | 1.61881 / 63.9 | element 2, asphere |
| 4 | 10.566 | 4.87 | air | asphere |
| 5 | -16.476 | 0.55 | 1.59282 / 68.6 | element 3 |
| 6 | 62.14 | 0.1 | air |  |
| 7 | 23.195 | 1.89 | 1.89286 / 20.4 | element 4 |
| 8 | -226.162 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.168 | 2.69 | 1.83441 / 37.3 | element 5, asphere |
| 11 | -30.91 | 0.73 | air | asphere |
| 12 | -39.24 | 0.5 | 1.7552 / 27.5 | element 6 |
| 13 | 23.586 | 0.37 | air |  |
| 14 | 21.518 | 0.45 | 2.0033 / 28.3 | element 7 |
| 15 | 5.299 | 4.34 | 1.53775 / 74.7 | element 8 |
| 16 | -11.873 | d16 | air |  |
| 17 | -37.146 | 0.5 | 1.62263 / 58.2 | element 9 |
| 18 | 28.833 | d18 | air | asphere |
| 19 | 119.94 | 2.76 | 1.497 / 81.5 | element 10 |
| 20 | -20.643 | d20 | air |  |
| 21 | -84.339 | 1.12 | 1.5316 / 55.8 | element 11, asphere |
| 22 | -36.553 | 4.43 | air |  |
| 23 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.71 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.30686E-03 | -3.6648E-05 | 8.27749E-07 | -1.0926E-08 | 7.3886E-11 | -1.90474E-13 |
| 4 | 0 | 1.38307E-03 | -2.83353E-05 | 1.12519E-07 | 2.11604E-08 | -5.74648E-10 | 4.59013E-12 |
| 10 | 0 | -6.61407E-05 | -9.98056E-07 | 1.80942E-07 | -1.0807E-08 | 3.01433E-10 | 0 |
| 11 | 0 | 2.13642E-04 | -1.85325E-06 | 1.94407E-07 | -1.1486E-08 | 3.45297E-10 | 0 |
| 18 | 0 | 1.95983E-04 | -1.36279E-05 | 2.57844E-06 | -2.99184E-07 | 1.72626E-08 | -3.88621E-10 |
| 21 | 0 | 9.58672E-06 | -2.78386E-07 | 5.96411E-10 | -2.30074E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.06 | mm | 0.0282 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.2 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.06 | mm | 0.0282 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.83 deg, position 2 | 7.46 | mm | 0.149 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.06 | mm | 0.0282 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.03 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.59531), `ih_2` (calculated 7.0349): the printed height is
  that without distortion.
