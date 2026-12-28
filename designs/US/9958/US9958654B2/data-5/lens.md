# Zoom lens, 10 elements, 2.77 to 13.43 mm, f/1.7 to 1.78

- lens: US9958654B2/data-5
- source: US9958654B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.77 to 13.43
- f_number: 1.7 to 1.78
- half_field_deg: 29.62 to 6.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.77 to 13.43
mm at f/1.7 to 1.78, with a half field of 29.62 to 6.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.77 | 1.7 | 29.62 | 0.52 | 6.89 | 1.79 | 2.81 |
| 2 | 7.04 | 1.84 | 12.6 | 4.48 | 2.93 | 1.04 | 3.56 |
| 3 | 13.43 | 1.78 | 6.69 | 6.71 | 0.7 | 1.29 | 3.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.084 | 0.6 | 1.95906 / 17.5 | element 1 |
| 2 | 12.225 | 2.77 | 1.7725 / 49.6 | element 2 |
| 3 | 79.426 | 0.15 | air |  |
| 4 | 11.052 | 1.82 | 1.91082 / 35.3 | element 3 |
| 5 | 29.345 | d5 | air |  |
| 6 | 31.941 | 0.35 | 1.83481 / 42.7 | element 4 |
| 7 | 3.656 | 2.04 | air |  |
| 8 | -10.025 | 0.3 | 1.59522 / 67.7 | element 5 |
| 9 | 6.69 | 0.6 | air |  |
| 10 | 6.708 | 0.81 | 1.95906 / 17.5 | element 6 |
| 11 | 13.925 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 4.843 | 1.2 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 6.403 | d14 | air |  |
| 15 | 7.051 | 2.73 | 1.6935 / 53.2 | element 8, asphere |
| 16 | -8.235 | 0.62 | air | asphere |
| 17 | -31.782 | 0.3 | 1.95906 / 17.5 | element 9 |
| 18 | 7.847 | 1.6 | 1.7725 / 49.6 | element 10 |
| 19 | -9.863 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -8.86159E-04 | -7.29559E-05 | -3.33828E-06 | 2.56347E-07 |
| 15 | 0 | -8.55322E-04 | 1.87145E-04 | -1.71454E-05 | 2.49834E-06 |
| 16 | 0 | 1.87063E-03 | -1.60206E-05 | 2.64238E-05 | -6.84566E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.77 | mm | 0.0111 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.44 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.62 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.04 | mm | 0.0282 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.19 | mm | 0.0208 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 13.43 | mm | 0.0537 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.94 | mm | 0.0198 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.69 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.49198): the printed height is that without distortion.
