# Camera lens, 15 elements, 34.99 mm, f/1.42

- lens: US12007538B2/example-4
- source: US12007538B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.99
- f_number: 1.42
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 15 elements and 5 aspheric surfaces. The focal length is 34.99 mm at
f/1.42, with a half field of 31.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.481 | 1.8 | 1.56104 / 67.5 | element 1 |
| 2 | 27.165 | 7.96 | air |  |
| 3 | 85.118 | 6.37 | 1.98382 / 23.2 | element 2 |
| 4 | -79.575 | 1.5 | 1.70805 / 23.1 | element 3 |
| 5 | 200 | 5 | air |  |
| 6 | -53.905 | 1.5 | 1.75783 / 21.3 | element 4 |
| 7 | 4005.431 | 5 | air |  |
| 8 | -346.838 | 5 | 1.8135 / 41 | element 5 |
| 9 | -55.152 | 7.79 | air |  |
| 10 | -35.679 | 2 | 1.60804 / 34.7 | element 6 |
| 11 | 57.096 | 8.94 | 1.72164 / 55 | element 7 |
| 12 | -48.302 | 5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 38.259 | 7.9 | 1.72916 / 54.7 | element 8, asphere |
| 15 | -297.694 | 0.1 | air |  |
| 16 | 41.058 | 2.51 | 1.95906 / 17.5 | element 9 |
| 17 | 46.349 | 1.5 | 1.95097 / 23.6 | element 10 |
| 18 | 36.525 | 13.68 | air | asphere |
| 19 | -24.299 | 1.92 | 1.79648 / 23.4 | element 11 |
| 20 | -334.89 | 0.1 | air |  |
| 21 | 96.418 | 7 | 1.89042 / 34.5 | element 12, asphere |
| 22 | -25.452 | 2 | air | asphere |
| 23 | -46.469 | 6 | 1.48874 / 79.6 | element 13 |
| 24 | -27.438 | 0.1 | air |  |
| 25 | -62.014 | 1.5 | 2.0009 / 28.6 | element 14, asphere |
| 26 | 168.826 | 4.41 | air |  |
| 27 | -69.131 | 2 | 1.99637 / 28.1 | element 15 |
| 28 | -99.997 | 9 | air |  |
| 29 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0697036 | 2.89112E-06 | 1.10152E-09 | 4.71797E-12 | -8.51459E-15 |
| 18 | -0.219174 | 4.88411E-06 | 8.32575E-09 | 3.36589E-11 | 6.01223E-14 |
| 21 | 0 | -4.89034E-06 | 2.32513E-08 | -3.72112E-11 | 3.61493E-14 |
| 22 | 0 | 1.13629E-05 | 2.14897E-09 | 2.60152E-11 | 0 |
| 25 | 0.906819 | -1.12883E-05 | -1.68567E-08 | -5.89874E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.99 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.05 | mm | 0.0442 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.73 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.6956): the printed height is that without distortion.
