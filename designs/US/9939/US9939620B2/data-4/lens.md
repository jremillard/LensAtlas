# Zoom lens, 13 elements, 4.63 to 179.82 mm, f/1.65 to 4.6

- lens: US9939620B2/data-4
- source: US9939620B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.63 to 179.82
- f_number: 1.65 to 4.6
- half_field_deg: 32.91 to 0.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4.63 to 179.82
mm at f/1.65 to 4.6, with a half field of 32.91 to 0.96 degrees. The table gives 4 positions.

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
| 1 | 4.63 | 1.65 | 32.91 | 0.6 | 41.21 | 7.37 | 12.27 |
| 2 | 9.27 | 1.92 | 17.92 | 15.57 | 26.24 | 5.11 | 14.53 |
| 3 | 38.37 | 2.74 | 4.47 | 32.91 | 8.91 | 2.74 | 16.9 |
| 4 | 179.82 | 4.6 | 0.96 | 40 | 1.81 | 17.2 | 2.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.897 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 59.055 | 7.29 | 1.497 / 81.5 | element 2 |
| 3 | -226.123 | 0.15 | air |  |
| 4 | 56.71 | 5.16 | 1.497 / 81.5 | element 3 |
| 5 | 2867.002 | 0.1 | air |  |
| 6 | 36.896 | 3.99 | 1.59522 / 67.7 | element 4 |
| 7 | 90.14 | d7 | air |  |
| 8 | 59.875 | 0.55 | 2.001 / 29.1 | element 5 |
| 9 | 8.694 | 3.71 | air |  |
| 10 | -45.667 | 0.5 | 1.91082 / 35.3 | element 6 |
| 11 | 23.405 | 0.95 | air |  |
| 12 | 17.986 | 3.2 | 1.95906 / 17.5 | element 7 |
| 13 | -53.953 | 0.5 | 1.91082 / 35.3 | element 8 |
| 14 | 114.496 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 15.956 | 2.95 | 1.713 / 53.9 | element 9 |
| 17 | 234.501 | 9.73 | air |  |
| 18 | -12.566 | 1 | 1.88202 / 37.2 | element 10, asphere |
| 19 | 20.502 | 0.88 | air | asphere |
| 20 | 24.793 | 4.6 | 1.497 / 81.5 | element 11 |
| 21 | -10.96 | d21 | air |  |
| 22 | 15.267 | 5.63 | 1.4971 / 81.6 | element 12, asphere |
| 23 | -17.464 | 0.6 | 1.92286 / 18.9 | element 13 |
| 24 | -20.426 | d24 | air |  |
| 25 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 26 | infinity | 3.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 1.77076 | -1.35502E-05 | 4.01637E-06 | 4.26506E-08 | 1.16196E-13 |
| 19 | 0.772282 | -7.82141E-05 | 3.11249E-06 | -2.22545E-08 | 9.78897E-13 |
| 22 | -1.06421 | -2.53446E-05 | -9.86042E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.02 | mm | 0.0681 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.91 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.27 | mm | 0.0371 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.28 | mm | 0.0771 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.92 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 38.37 | mm | 0.153 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.66 | mm | 0.0866 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.47 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 179.82 | mm | 0.719 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 7.19 | mm | 0.0899 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 0.96 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.86992), `ih_2` (calculated 3.1327): the printed height is
  that without distortion.
