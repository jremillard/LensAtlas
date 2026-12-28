# Zoom lens, 10 elements, 2.77 to 13.44 mm, f/1.81 to 1.85

- lens: US9958654B2/data-1
- source: US9958654B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.77 to 13.44
- f_number: 1.81 to 1.85
- half_field_deg: 29.62 to 6.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 2.77 to 13.44
mm at f/1.81 to 1.85, with a half field of 29.62 to 6.69 degrees. The table gives 3 positions.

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
| 1 | 2.77 | 1.81 | 29.62 | 0.67 | 7.91 | 2.87 | 2 |
| 2 | 6.71 | 1.85 | 13.2 | 5.25 | 3.33 | 2.07 | 2.8 |
| 3 | 13.44 | 1.85 | 6.69 | 7.83 | 0.75 | 2.31 | 2.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.353 | 0.6 | 1.95906 / 17.5 | element 1 |
| 2 | 19.639 | 2.98 | 1.7725 / 49.6 | element 2 |
| 3 | -54.834 | 0.15 | air |  |
| 4 | 10.377 | 1.71 | 1.91082 / 35.3 | element 3 |
| 5 | 18.634 | d5 | air |  |
| 6 | 30.803 | 0.35 | 1.91082 / 35.3 | element 4 |
| 7 | 4.155 | 1.95 | air |  |
| 8 | -6.528 | 0.3 | 1.804 / 46.6 | element 5 |
| 9 | 13.26 | 0.75 | air |  |
| 10 | 16.748 | 1.12 | 1.95906 / 17.5 | element 6 |
| 11 | -23.5 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 3.925 | 1.56 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -15.383 | 0.15 | air | asphere |
| 15 | 10.215 | 0.35 | 1.85478 / 24.8 | element 8 |
| 16 | 3.474 | d16 | air |  |
| 17 | 8.435 | 2.11 | 1.76802 / 49.2 | element 9, asphere |
| 18 | -4.41 | 0.3 | 1.95906 / 17.5 | element 10 |
| 19 | -10.04 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51 / 60 |  |
| 21 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.61689E-03 | -1.05853E-04 | 1.31876E-05 | -1.52375E-06 |
| 14 | 0 | 1.58816E-03 | -4.35039E-05 | 0 | 0 |
| 17 | 0 | -6.18176E-04 | 7.13098E-05 | -2.67476E-05 | 1.87492E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.77 | mm | 0.0111 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.63 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.62 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.71 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.2 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.44 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.19 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.69 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.48185): the printed height is that without distortion.
