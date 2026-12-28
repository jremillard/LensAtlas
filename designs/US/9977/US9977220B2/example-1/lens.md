# Camera lens, 11 elements, 33.35 mm, f/2.3

- lens: US9977220B2/example-1
- source: US9977220B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.35
- f_number: 2.3
- half_field_deg: 28.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements and one aspheric surface. The focal length
is 33.35 mm at f/2.3, with a half field of 28.04 degrees.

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
- Half field: 28.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 74.105 | 2.5 | 1.43875 / 94.9 | element 1 |
| 4 | 23.902 | 8.81 | air |  |
| 5 | -257.986 | 2.5 | 1.497 / 81.5 | element 2 |
| 6 | 46.595 | 14.2 | air |  |
| 7 | 36.182 | 7.07 | 1.85478 / 24.8 | element 3 |
| 8 | -358.222 | 14.27 | air |  |
| 9 | -39.018 | 1.5 | 1.85478 / 24.8 | element 4 |
| 10 | 22.835 | 7.08 | 1.59522 / 67.7 | element 5 |
| 11 | -49.957 | 1.31 | air |  |
| 12 | infinity | 0.49 | air | stop |
| 13 | 27.871 | 7.64 | 1.59522 / 67.7 | element 6 |
| 14 | -45.955 | 7.26 | air |  |
| 15 | -26.107 | 2 | 1.65412 / 39.7 | element 7 |
| 16 | 21.324 | 6.29 | 1.59522 / 67.7 | element 8 |
| 17 | -132.424 | 3.64 | air |  |
| 18 | 35.305 | 6.75 | 1.80809 / 22.8 | element 9 |
| 19 | -127.887 | 12.45 | air |  |
| 20 | -23.734 | 2.5 | 1.834 / 37.2 | element 10 |
| 21 | -318.91 | 0.68 | air | asphere |
| 22 | 37.766 | 4.46 | 1.90366 / 31.3 | element 11 |
| 23 | 63.653 | 7.99 | air |  |
| 24 | infinity | 1 | 1.51 / 63 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.76765E-05 | -1.57841E-08 | -2.15323E-11 | -1.316E-13 | 1.65866E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.35 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.15 | mm | 0.0406 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.04 deg | 17.76 | mm | 0.355 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.8836): the printed height is that without distortion.
