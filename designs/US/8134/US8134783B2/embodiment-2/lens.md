# Zoom lens, 10 elements, 3.62 to 72.39 mm, f/1.85 to 3.5

- lens: US8134783B2/embodiment-2
- source: US8134783B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.62 to 72.39
- f_number: 1.85 to 3.5
- half_field_deg: 28.89 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 10 elements and 2 aspheric surfaces. The focal length is
3.62 to 72.39 mm at f/1.85 to 3.5, with a half field of 28.89 to 1.58 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.62 | 1.85 | 28.89 | 0.55 | 22.22 | 5.64 | 6.64 |
| 2 | 9.89 | 2.2 | 11.43 | 10.63 | 12.13 | 3.07 | 9.22 |
| 3 | 72.39 | 3.5 | 1.58 | 20.72 | 2.05 | 9.43 | 2.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.369 | 1.2 | 1.8466 / 23.4 | element 1 |
| 2 | 22.958 | 4.69 | 1.60311 / 60.6 | element 2 |
| 3 | -264.248 | 0.2 | air |  |
| 4 | 20.207 | 2.71 | 1.6968 / 55.5 | element 3 |
| 5 | 51.401 | d5 | air |  |
| 6 | 27.518 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.535 | 2.28 | air |  |
| 8 | -17.635 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 7.145 | 0.86 | air |  |
| 10 | 9.172 | 1.5 | 1.92286 / 18.9 | element 6 |
| 11 | 39.382 | d11 | air |  |
| 12 | infinity | 1.56 | air | stop |
| 13 | 6.897 | 3.03 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -43.01 | 0.15 | air | asphere |
| 15 | 10.827 | 0.7 | 1.84666 / 23.8 | element 8 |
| 16 | 6.232 | d16 | air |  |
| 17 | 12.586 | 2.96 | 1.48749 / 70.2 | element 9 |
| 18 | -5.717 | 0.6 | 1.8061 / 33.3 | element 10 |
| 19 | -9.733 | d19 | air |  |
| 20 | infinity | 2 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.541383 | -1.52169E-05 | -1.89205E-07 | 9.8985E-09 |
| 14 | -32.1918 | 2.03935E-04 | -2.22126E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.62 | mm | 0.0145 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.96 | mm | 0.0358 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.89 deg, position 1 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.89 | mm | 0.0396 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.54 | mm | 0.0462 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.43 deg, position 2 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 72.39 | mm | 0.29 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.17 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.58 deg, position 3 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.90678): the printed height is that without distortion.
