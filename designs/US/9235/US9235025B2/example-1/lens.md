# Camera lens, 10 elements, 49.53 mm, f/1.45

- lens: US9235025B2/example-1
- source: US9235025B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.53
- f_number: 1.45
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Imaging optical system and image pickup
apparatus including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 49.53
mm at f/1.45, with a half field of 23.6 degrees.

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
- Half field: 23.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.471 | 5.22 | 1.854 / 40.4 | element 1 |
| 2 | -169.176 | 1.55 | air | asphere |
| 3 | -78.868 | 1.3 | 1.80809 / 22.8 | element 2 |
| 4 | 131.78 | 0.2 | air |  |
| 5 | 85.204 | 4.9 | 1.883 / 40.8 | element 3 |
| 6 | -88.169 | 0.48 | air |  |
| 7 | 294.021 | 3.04 | 1.80809 / 22.8 | element 4 |
| 8 | -69.834 | 1.6 | 1.7725 / 49.6 | element 5 |
| 9 | 32.32 | 11.19 | air | asphere |
| 10 | infinity | 0.7 | air | stop |
| 11 | 51.567 | 5.49 | 1.804 / 46.6 | element 6 |
| 12 | -30.6 | 1.2 | 1.65412 / 39.7 | element 7 |
| 13 | 30.799 | 7.37 | air |  |
| 14 | -16.352 | 1.5 | 1.85478 / 24.8 | element 8 |
| 15 | 70.692 | 7.43 | 1.883 / 40.8 | element 9 |
| 16 | -28.636 | 0.15 | air |  |
| 17 | 153.506 | 8.05 | 1.854 / 40.4 | element 10 |
| 18 | -33.829 | 38.1 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.89259E-06 | -7.63221E-10 | -2.2325E-13 | 2.49921E-15 | 0 |
| 9 | 0 | 8.69296E-07 | 1.56418E-08 | -1.51039E-10 | 7.43393E-13 | -1.49889E-15 |
| 18 | 0 | 4.17822E-06 | 2.03663E-09 | 1.86499E-13 | 8.53744E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.53 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.1 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.6 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
