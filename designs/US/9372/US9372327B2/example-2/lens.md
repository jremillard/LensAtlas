# Zoom lens, 11 elements, 5.05 to 77.6 mm, f/3.56 to 6.3

- lens: US9372327B2/example-2
- source: US9372327B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 77.6
- f_number: 3.56 to 6.3
- half_field_deg: 34.02 to 2.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.05 to 77.6 mm at f/3.56
to 6.3, with a half field of 34.02 to 2.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 3.56 | 34.02 | 0.7 | 22.68 | 5.5 | 4.83 |
| 2 | 32.27 | 5.37 | 6.85 | 19.46 | 3.11 | 2.19 | 17.06 |
| 3 | 77.6 | 6.3 | 2.86 | 28.14 | 1.43 | 21.38 | 6.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.393 | 1 | 1.85478 / 24.8 | element 1 |
| 2 | 26.579 | 2.9 | 1.497 / 81.5 | element 2 |
| 3 | 147.678 | 0.2 | air |  |
| 4 | 30.066 | 2.2 | 1.6968 / 55.5 | element 3 |
| 5 | 129.148 | d5 | air |  |
| 6 | 116.403 | 0.65 | 1.804 / 46.6 | element 4 |
| 7 | 6.456 | 3.84 | air |  |
| 8 | -18.026 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 50.079 | 0.2 | air |  |
| 10 | 14.479 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 39.813 | d11 | air |  |
| 12 | infinity | 0.46 | air | stop |
| 13 | 5.635 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -18.059 | 0.86 | air | asphere |
| 15 | 14.373 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 4.399 | 0.24 | air |  |
| 17 | 5.161 | 1.4 | 1.48749 / 70.2 | element 9 |
| 18 | 8.809 | 0.9 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 18.2 | 1.85 | 1.7725 / 49.6 | element 10 |
| 21 | -59.285 | 0.5 | 1.80518 / 25.4 | element 11 |
| 22 | 136.624 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.122756 | -4.57597E-04 | -6.07163E-06 | -1.09704E-07 | -1.03455E-08 |
| 14 | -9.28657 | 1.29315E-04 | -1.56686E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.02 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 32.27 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.72 | mm | 0.0749 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.85 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.96 | mm | 0.0388 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.86 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, stop.
- **Doubtful value** `ih_1` (calculated 3.01839): the printed height is that without distortion.
