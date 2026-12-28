# Zoom lens, 14 elements, 4.39 to 129.02 mm, f/1.65 to 4.7

- lens: US10133042B2/data-1
- source: US10133042B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 129.02
- f_number: 1.65 to 4.7
- half_field_deg: 34.34 to 1.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 4.39 to 129.02
mm at f/1.65 to 4.7, with a half field of 34.34 to 1.33 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 1.65 | 34.34 | 0.6 | 31.95 | 7.15 | 1.03 |
| 2 | 44.42 | 2.74 | 3.86 | 25.98 | 6.57 | 2.3 | 5.88 |
| 3 | 129.02 | 4.7 | 1.33 | 31.55 | 1 | 7.59 | 0.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.601 | 1.25 | 1.90366 / 31.3 | element 1 |
| 2 | 33.475 | 5.76 | 1.497 / 81.5 | element 2 |
| 3 | 297.575 | 0.1 | air |  |
| 4 | 36.751 | 4.23 | 1.497 / 81.5 | element 3 |
| 5 | 449.604 | 0.1 | air |  |
| 6 | 33.071 | 2.2 | 1.497 / 81.5 | element 4 |
| 7 | 72.074 | d7 | air |  |
| 8 | 354.226 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.094 | 2.92 | air |  |
| 10 | -25.844 | 0.4 | 2.001 / 29.1 | element 6 |
| 11 | 35.664 | 0.2 | air |  |
| 12 | 14.224 | 2.28 | 1.95906 / 17.5 | element 7 |
| 13 | -15.873 | 0.4 | 1.95375 / 32.3 | element 8 |
| 14 | 46.312 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 11.886 | 5.67 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -22.24 | 0.16 | air | asphere |
| 18 | 66.126 | 0.55 | 1.95375 / 32.3 | element 10 |
| 19 | 14.198 | d19 | air |  |
| 20 | 11.931 | 3.84 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -11.305 | 0.5 | 1.92286 / 18.9 | element 12 |
| 22 | -16.898 | d22 | air |  |
| 23 | 29.226 | 0.5 | 1.883 / 40.8 | element 13 |
| 24 | 8.5 | 1.37 | air |  |
| 25 | infinity | 9.5 | 1.90366 / 31.3 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | 10.165 | 1.32 | 1.58313 / 59.4 | element 14 |
| 28 | 28.185 | 3.8 | air |  |
| 29 | infinity | 1.45 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.592505 | -2.62511E-05 | 1.63395E-07 | -1.05446E-09 |
| 17 | -4.09575 | 8.04077E-05 | -2.94823E-07 | 0 |
| 20 | -2.21757 | 5.45268E-05 | -1.17004E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.25 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.34 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 44.42 | mm | 0.178 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.25 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.86 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 129.02 | mm | 0.516 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.25 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.33 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.77012), `ih_3` (calculated 3.06146): the printed height
  is that without distortion.
