# Zoom lens, 12 elements, 4.43 to 146.17 mm, f/1.65 to 5.18

- lens: US8570663B2/example-4
- source: US8570663B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.43 to 146.17
- f_number: 1.65 to 5.18
- half_field_deg: 34.09 to 1.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 4.43 to 146.17
mm at f/1.65 to 5.18, with a half field of 34.09 to 1.18 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.65 | 34.09 | 0.6 | 25.09 | 1.5 | 12.35 | 12.55 |
| 2 | 45.28 | 4.19 | 3.79 | 20.11 | 5.58 | 0.93 | 4.59 | 20.89 |
| 3 | 63.65 | 4.46 | 2.7 | 22.01 | 3.68 | 0.87 | 7.13 | 18.4 |
| 4 | 146.17 | 5.18 | 1.18 | 24.39 | 1.3 | 0.8 | 22.47 | 3.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.481 | 1.2 | 2.00069 / 25.5 | element 1 |
| 2 | 31.972 | 5.23 | 1.497 / 81.5 | element 2 |
| 3 | 187.248 | 0.15 | air |  |
| 4 | 37.076 | 3.56 | 1.59522 / 67.7 | element 3 |
| 5 | 168.553 | 0.1 | air |  |
| 6 | 25.151 | 3.26 | 1.59522 / 67.7 | element 4 |
| 7 | 62.156 | d7 | air |  |
| 8 | 45.423 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 5.69 | 2.92 | air |  |
| 10 | -33.605 | 0.4 | 2.001 / 29.1 | element 6 |
| 11 | 18.249 | 0.2 | air |  |
| 12 | 11.478 | 2.48 | 1.95906 / 17.5 | element 7 |
| 13 | -21.679 | 0.4 | 1.91082 / 35.3 | element 8 |
| 14 | 42.431 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 12.05 | 3.62 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -33.774 | 0.1 | air | asphere |
| 18 | 19.082 | 0.55 | 2.001 / 29.1 | element 10 |
| 19 | 11.564 | d19 | air |  |
| 20 | 21.116 | 3.27 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -11.709 | 0.5 | 1.94595 / 18 | element 12 |
| 22 | -15.977 | d22 | air |  |
| 23 | infinity | 3 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A9 |
|---|---|---|---|---|---|---|
| 16 | -1.72748 | 0 | 1.08075E-05 | 0 | 7.61553E-09 | -2.16187E-10 |
| 17 | 0.243903 | 0 | 1.49463E-05 | 0 | -6.14761E-08 | 0 |
| 20 | -10.7912 | 8.59818E-05 | 0 | -7.48089E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.53 | mm | 0.0621 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.09 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 45.28 | mm | 0.181 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.87 | mm | 0.0955 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.79 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 63.65 | mm | 0.255 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.38 | mm | 0.0855 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 146.17 | mm | 0.585 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.12 | mm | 0.0731 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.18 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.89692): the printed height is that without distortion.
