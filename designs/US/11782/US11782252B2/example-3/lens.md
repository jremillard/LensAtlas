# Camera lens, 13 elements, 24.652 mm, f/1.85

- lens: US11782252B2/example-3
- source: US11782252B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.652
- f_number: 1.85
- half_field_deg: 41.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image capturing
apparatus including the same". It has 13 elements and 4 aspheric surfaces. The focal length is
24.652 mm at f/1.85, with a half field of 41.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.267 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.294 | 2 | 1.98612 / 16.5 | element 1 |
| 2 | 20.659 | 8.62 | air |  |
| 3 | 124.059 | 2.3 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 34.294 | 9.42 | air | asphere |
| 5 | 37.686 | 4.6 | 2.00272 / 19.3 | element 3 |
| 6 | 3213.278 | 7.95 | air |  |
| 7 | -35.25 | 1.1 | 1.65412 / 39.7 | element 4 |
| 8 | 41.565 | 1.8 | air |  |
| 9 | 38.751 | 5.12 | 1.95375 / 32.3 | element 5 |
| 10 | -54.359 | 1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 40.904 | 6.76 | 1.618 / 63.3 | element 6 |
| 13 | -20.902 | 1 | 1.8081 / 22.8 | element 7 |
| 14 | 120.048 | 2.87 | air |  |
| 15 | -27.052 | 0.85 | 1.53172 / 48.8 | element 8 |
| 16 | 15.508 | 6.84 | 1.497 / 81.5 | element 9 |
| 17 | -71.726 | 0.5 | air |  |
| 18 | 28.109 | 6.51 | 1.72916 / 54.7 | element 10 |
| 19 | -53.978 | 5.32 | air |  |
| 20 | -98.87 | 1.2 | 1.75211 / 25 | element 11 |
| 21 | 221.536 | 3.45 | air |  |
| 22 | -149.243 | 1.7 | 1.88202 / 37.2 | element 12, asphere |
| 23 | 84.715 | 0.2 | air | asphere |
| 24 | 34.379 | 5.14 | 1.497 / 81.5 | element 13 |
| 25 | 147.518 | 13.05 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.25856E-06 | -1.67012E-08 | 0 | 0 |
| 4 | 0 | -1.0245E-05 | -3.0779E-08 | -2.75699E-11 | 5.8953E-14 |
| 22 | 0 | -1.0948E-04 | 4.43415E-07 | -9.60874E-10 | 0 |
| 23 | 0 | -6.3805E-05 | 5.14863E-07 | -9.66883E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.652 | mm | 0.0986 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.91 | mm | 0.0596 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.267 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
