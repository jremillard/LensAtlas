# Camera lens, 11 elements, 33.3 mm, f/2.3

- lens: US9977220B2/example-5
- source: US9977220B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.3
- f_number: 2.3
- half_field_deg: 28.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements and one aspheric surface. The focal length
is 33.3 mm at f/2.3, with a half field of 28.07 degrees.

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
- Half field: 28.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | -756.254 | 2.5 | 1.43875 / 94.9 | element 1 |
| 4 | 23.669 | 5.18 | air |  |
| 5 | 241.465 | 2.5 | 1.497 / 81.5 | element 2 |
| 6 | 30.573 | 7.47 | air |  |
| 7 | 27.483 | 7.8 | 1.85478 / 24.8 | element 3 |
| 8 | -257.43 | 8.51 | air |  |
| 9 | -37.126 | 1.5 | 1.85478 / 24.8 | element 4 |
| 10 | 18.43 | 7.5 | 1.59522 / 67.7 | element 5 |
| 11 | -48.707 | 0.1 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 25.327 | 7.7 | 1.59522 / 67.7 | element 6 |
| 14 | -44.495 | 7.24 | air |  |
| 15 | -23.719 | 2 | 1.65412 / 39.7 | element 7 |
| 16 | 19.603 | 6.9 | 1.59522 / 67.7 | element 8 |
| 17 | -119.93 | 0.15 | air |  |
| 18 | 36.095 | 5.7 | 1.80809 / 22.8 | element 9 |
| 19 | -117.895 | 14.52 | air |  |
| 20 | -20.283 | 2.5 | 1.83481 / 42.7 | element 10 |
| 21 | -79.446 | 0.3 | air | asphere |
| 22 | 39.556 | 5.35 | 1.883 / 40.8 | element 11 |
| 23 | 87.585 | 7.98 | air |  |
| 24 | infinity | 1 | 1.51 / 63 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 2.1357E-05 | -2.67694E-08 | 2.07658E-10 | -1.60296E-12 | 3.19219E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.3 | mm | 0.133 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.14 | mm | 0.0406 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.07 deg | 17.76 | mm | 0.355 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 16.8365): the printed height is that without distortion.
