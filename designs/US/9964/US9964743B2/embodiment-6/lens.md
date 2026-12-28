# Zoom lens, 13 elements, 4 to 7.68 mm, f/1.5 to 1.8

- lens: US9964743B2/embodiment-6
- source: US9964743B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4 to 7.68
- f_number: 1.5 to 1.8
- half_field_deg: 36.87 to 21.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4 to 7.68 mm at
f/1.5 to 1.8, with a half field of 36.87 to 21.33 degrees. The table gives 4 positions.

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
| 1 | 4 | 1.5 | 36.87 | 0.55 | 33.87 | 10.62 | 3.83 |
| 2 | 35.92 | 2.8 | 4.77 | 23.9 | 7.92 | 3.48 | 13.56 |
| 3 | 120 | 4 | 1.43 | 29.74 | 1.75 | 14.09 | 3.28 |
| 4 | 7.68 | 1.8 | 21.33 | 9.31 | 22.04 | 10.38 | 7.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.257 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 37.826 | 5.95 | 1.497 / 81.5 | element 2 |
| 3 | 294.5 | 0.15 | air |  |
| 4 | 40.078 | 4.24 | 1.59522 / 67.7 | element 3 |
| 5 | 159.339 | 0.1 | air |  |
| 6 | 33.266 | 3.11 | 1.59522 / 67.7 | element 4 |
| 7 | 72.907 | d7 | air |  |
| 8 | 117.835 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.904 | 3.58 | air |  |
| 10 | -25.819 | 0.4 | 1.91082 / 35.3 | element 6 |
| 11 | 27.286 | 0.12 | air |  |
| 12 | 14.106 | 3.01 | 1.95906 / 17.5 | element 7 |
| 13 | -18.607 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 68.948 | d14 | air |  |
| 15 | infinity | 0.34 | air | stop |
| 16 | 14.327 | 3.52 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -35.03 | 0.06 | air | asphere |
| 18 | 9.311 | 2.96 | 1.72916 / 54.7 | element 10 |
| 19 | 90.528 | 0.89 | air |  |
| 20 | 57.178 | 0.55 | 1.85478 / 24.8 | element 11 |
| 21 | 6.372 | d21 | air |  |
| 22 | 11.103 | 2.15 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -29.385 | 0.5 | 1.85478 / 24.8 | element 13 |
| 24 | -46.711 | d24 | air |  |
| 25 | infinity | 1.44 | 1.515 / 70 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.267885 | -4.34584E-05 | -3.63169E-08 | -8.40707E-10 |
| 17 | 1.89767 | 4.53309E-05 | -1.54397E-08 | 0 |
| 22 | -3.60972 | 2.53831E-04 | -7.90455E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.78 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.87 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35.92 | mm | 0.144 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.51 | mm | 0.062 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.77 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.23 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.43 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 7.68 | mm | 0.0307 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.09 | mm | 0.0364 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 21.33 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.75222): the printed height is that without distortion.
