# Camera lens, 11 elements, 25.2 mm, f/2.3

- lens: US9977220B2/example-4
- source: US9977220B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.2
- f_number: 2.3
- half_field_deg: 35.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements and one aspheric surface. The focal length
is 25.2 mm at f/2.3, with a half field of 35.18 degrees.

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
- Half field: 35.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 59.284 | 2.5 | 1.59522 / 67.7 | element 1 |
| 4 | 24.02 | 9.43 | air |  |
| 5 | -439.473 | 2.5 | 1.497 / 81.5 | element 2 |
| 6 | 30.963 | 24.57 | air |  |
| 7 | 48.918 | 6.86 | 1.85478 / 24.8 | element 3 |
| 8 | -167.692 | 17.66 | air |  |
| 9 | -58.295 | 1.5 | 1.85478 / 24.8 | element 4 |
| 10 | 26.123 | 7.14 | 1.59522 / 67.7 | element 5 |
| 11 | -42.77 | 1.1 | air |  |
| 12 | infinity | 0.47 | air | stop |
| 13 | 23.514 | 7.61 | 1.497 / 81.5 | element 6 |
| 14 | -65.975 | 8.05 | air |  |
| 15 | -30.108 | 2 | 1.65412 / 39.7 | element 7 |
| 16 | 18.566 | 5.89 | 1.497 / 81.5 | element 8 |
| 17 | 453.844 | 0.15 | air |  |
| 18 | 33.973 | 5.62 | 1.80809 / 22.8 | element 9 |
| 19 | -107.417 | 14.2 | air |  |
| 20 | -24.817 | 2.5 | 1.834 / 37.2 | element 10 |
| 21 | -62.995 | 0.68 | air | asphere |
| 22 | 35.061 | 4.01 | 1.90366 / 31.3 | element 11 |
| 23 | 47.048 | 8.05 | air |  |
| 24 | infinity | 1 | 1.51 / 63 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.75477E-05 | 1.13382E-08 | -5.29848E-11 | -1.45868E-13 | 2.76845E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.2 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.21 | mm | 0.0408 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.18 deg | 17.76 | mm | 0.355 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.4184): the printed height is that without distortion.
