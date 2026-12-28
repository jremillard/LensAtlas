# Camera lens, 10 elements, 50.75 mm, f/1.45

- lens: US9235025B2/example-4
- source: US9235025B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.75
- f_number: 1.45
- half_field_deg: 23.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging optical system and image pickup
apparatus including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 50.75
mm at f/1.45, with a half field of 23.09 degrees.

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
- Half field: 23.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.556 | 5.51 | 1.854 / 40.4 | element 1 |
| 2 | -185.573 | 1.55 | air | asphere |
| 3 | -82.615 | 1.3 | 1.80809 / 22.8 | element 2 |
| 4 | 116.619 | 0.2 | air |  |
| 5 | 95.909 | 4.83 | 1.883 / 40.8 | element 3 |
| 6 | -85.738 | 0.48 | air |  |
| 7 | 673.485 | 2.92 | 1.80809 / 22.8 | element 4 |
| 8 | -68.661 | 1.6 | 1.72916 / 54.7 | element 5 |
| 9 | 31.342 | 11.19 | air | asphere |
| 10 | infinity | 0.7 | air | stop |
| 11 | 49.193 | 4.72 | 1.804 / 46.6 | element 6 |
| 12 | -47.373 | 1.2 | 1.64769 / 33.8 | element 7 |
| 13 | 31.079 | 7.72 | air |  |
| 14 | -16.912 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | 170.183 | 7.47 | 1.883 / 40.8 | element 9 |
| 16 | -25.506 | 0.15 | air |  |
| 17 | 138.154 | 6.83 | 1.854 / 40.4 | element 10 |
| 18 | -42.713 | 38.29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.03324E-06 | -1.40953E-09 | 1.77105E-12 | 8.86546E-18 | 0 |
| 9 | 0 | 6.61881E-07 | 1.24378E-08 | -1.05623E-10 | 4.7196E-13 | -8.97003E-16 |
| 18 | 0 | 1.91816E-06 | 1.18504E-09 | -2.06851E-12 | 1.92835E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.75 | mm | 0.203 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.29 | mm | 0.153 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.09 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1786): the printed height is that without distortion.
