# Camera lens, 11 elements, 32.13 mm, f/2.3

- lens: US9977220B2/example-3
- source: US9977220B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.13
- f_number: 2.3
- half_field_deg: 28.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements and one aspheric surface. The focal length
is 32.13 mm at f/2.3, with a half field of 28.93 degrees.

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
- Half field: 28.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 57.936 | 2.5 | 1.43875 / 94.9 | element 1 |
| 4 | 20.805 | 12.44 | air |  |
| 5 | -99.353 | 2.5 | 1.497 / 81.5 | element 2 |
| 6 | 32.6 | 8.21 | air |  |
| 7 | 31.904 | 7.36 | 1.85478 / 24.8 | element 3 |
| 8 | -266.663 | 12.81 | air |  |
| 9 | -37.469 | 1.5 | 1.85478 / 24.8 | element 4 |
| 10 | 21.828 | 8.21 | 1.59522 / 67.7 | element 5 |
| 11 | -37.801 | 0.71 | air |  |
| 12 | infinity | 0.48 | air | stop |
| 13 | 29.318 | 8.75 | 1.59522 / 67.7 | element 6 |
| 14 | -50.014 | 8.1 | air |  |
| 15 | -28.994 | 2 | 1.65412 / 39.7 | element 7 |
| 16 | 19.124 | 6.59 | 1.59522 / 67.7 | element 8 |
| 17 | 818.847 | 0.19 | air |  |
| 18 | 38.982 | 5.76 | 1.80809 / 22.8 | element 9 |
| 19 | -97.219 | 15.39 | air |  |
| 20 | -27.518 | 2.5 | 1.834 / 37.2 | element 10 |
| 21 | -134.901 | 0.15 | air | asphere |
| 22 | 42.081 | 4.46 | 1.90366 / 31.3 | element 11 |
| 23 | 88.385 | 11.39 | air |  |
| 24 | infinity | 1 | 1.51 / 63 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.63931E-05 | -2.13156E-09 | 9.75212E-11 | -5.27212E-13 | 7.10561E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.13 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.55 | mm | 0.0542 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.93 deg | 17.76 | mm | 0.355 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.7949): the printed height is that without distortion.
