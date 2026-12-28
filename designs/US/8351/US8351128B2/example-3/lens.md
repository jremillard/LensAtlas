# Zoom lens, 6 elements, 6.05 to 19.5 mm, f/2.88 to 5.35

- lens: US8351128B2/example-3
- source: US8351128B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.05 to 19.5
- f_number: 2.88 to 5.35
- half_field_deg: 29.42 to 11.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 6.05 to 19.5 mm at f/2.88
to 5.35, with a half field of 29.42 to 11.24 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.05 | 2.88 | 29.42 | 13.7 | 4.93 | 4.3 |
| 2 | 15.12 | 4.52 | 14.38 | 3.04 | 12.22 | 5.36 |
| 3 | 23.79 | 6.17 | 9.25 | 0.44 | 19.51 | 6.42 |
| 4 | 10.63 | 3.69 | 18.22 | 6.04 | 8.57 | 4.83 |
| 5 | 19.5 | 5.35 | 11.24 | 1.44 | 15.86 | 5.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.025 | 1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 4.307 | 1.5 | air | asphere |
| 3 | 8.432 | 1.65 | 1.92286 / 18.9 | element 2 |
| 4 | 13.747 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.094 | 1.7 | 1.84954 / 40.1 | element 3, asphere |
| 7 | 14.36 | 0.5 | 1.80809 / 22.8 | element 4 |
| 8 | 3.553 | 0.8 | air |  |
| 9 | 12.687 | 1.1 | 1.7725 / 49.6 | element 5 |
| 10 | -22.698 | 0.1 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | 25.054 | 1.3 | 1.60311 / 60.6 | element 6 |
| 13 | 166.191 | d13 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -39.6866 | -8.54999E-04 | 1.02162E-05 | -6.66055E-08 | 2.90934E-10 |
| 2 | -3.56714 | 1.18808E-03 | -5.20546E-05 | 5.33892E-07 | 1.66565E-08 |
| 6 | -0.955343 | 1.1449E-03 | 1.05381E-05 | 3.96259E-06 | -1.90053E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.46 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.42 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.12 | mm | 0.0605 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.52 | mm | 0.0261 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.38 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.79 | mm | 0.0952 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.58 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.25 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 10.63 | mm | 0.0425 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.99 | mm | 0.024 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 18.22 deg, position 4 | 3.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 19.5 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 7.05 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 11.24 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.02385), `ih_4` (calculated 3.4001): the printed height is
  that without distortion.
- **Doubtful value** `bf_3` (calculated 7.61494): paraxial focus of the printed spaces is 7.61
  against printed BF 7.58.
