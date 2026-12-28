# Camera lens, 10 elements, 40 mm, f/2.3

- lens: US9977220B2/example-2
- source: US9977220B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.3
- half_field_deg: 23.94
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 10 elements and one aspheric surface. The focal length
is 40 mm at f/2.3, with a half field of 23.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 4 | air |  |
| 3 | -56.35 | 2.5 | 1.59522 / 67.7 | element 1 |
| 4 | 28.8 | 5.26 | air |  |
| 5 | 30.255 | 6.72 | 1.85478 / 24.8 | element 2 |
| 6 | -89.027 | 5.3 | air |  |
| 7 | -40.225 | 1.5 | 1.85478 / 24.8 | element 3 |
| 8 | 22.434 | 7.35 | 1.59522 / 67.7 | element 4 |
| 9 | -52.004 | 1.3 | air |  |
| 10 | infinity | 1.11 | air | stop |
| 11 | 25.152 | 8.15 | 1.59522 / 67.7 | element 5 |
| 12 | -42.481 | 4.35 | air |  |
| 13 | -25.73 | 2 | 1.6134 / 44.3 | element 6 |
| 14 | 19.639 | 6.34 | 1.59522 / 67.7 | element 7 |
| 15 | -184.458 | 0.15 | air |  |
| 16 | 40.933 | 4.55 | 1.84666 / 23.9 | element 8 |
| 17 | 367.01 | 15.35 | air |  |
| 18 | -16.588 | 2.5 | 1.65412 / 39.7 | element 9 |
| 19 | -135.429 | 0.15 | air | asphere |
| 20 | 49.956 | 5.23 | 1.90366 / 31.3 | element 10 |
| 21 | 506.948 | 7.72 | air |  |
| 22 | infinity | 1 | 1.51 / 63 |  |
| 23 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | 1.75209E-05 | -3.68607E-08 | -2.01974E-11 | 5.43609E-14 | -1.30678E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.88 | mm | 0.0395 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.94 deg | 17.76 | mm | 0.355 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.7446): the printed height is that without distortion.
