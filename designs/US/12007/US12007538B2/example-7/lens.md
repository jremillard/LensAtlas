# Camera lens, 16 elements, 34.98 mm, f/1.42

- lens: US12007538B2/example-7
- source: US12007538B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.98
- f_number: 1.42
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 16 elements and 5 aspheric surfaces. The focal length is 34.98 mm at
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
| 1 | 67.449 | 1.8 | 1.68358 / 57.1 | element 1 |
| 2 | 28.221 | 8.33 | air |  |
| 3 | 96.54 | 8.89 | 1.99684 / 24.5 | element 2 |
| 4 | -102.08 | 1.5 | 1.67605 / 57.5 | element 3 |
| 5 | 99.143 | 5 | air |  |
| 6 | -90.277 | 1.5 | 1.95906 / 17.5 | element 4 |
| 7 | 514.789 | 5 | air |  |
| 8 | 22960.745 | 5 | 1.79759 / 42.8 | element 5 |
| 9 | -63.988 | 5 | air |  |
| 10 | -32.071 | 2 | 1.70638 / 29.4 | element 6 |
| 11 | 157.991 | 9.75 | 1.59616 / 63.7 | element 7 |
| 12 | -33.862 | 25.84 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 41.562 | 11.81 | 1.72916 / 54.7 | element 8, asphere |
| 15 | -95.765 | 0.1 | air |  |
| 16 | 40.619 | 5.1 | 1.95906 / 17.5 | element 9 |
| 17 | 114.67 | 1.5 | 1.99879 / 25.9 | element 10 |
| 18 | 30 | 15.86 | air | asphere |
| 19 | -25.852 | 2.84 | 1.79684 / 20.3 | element 11 |
| 20 | -91.273 | 0.1 | air |  |
| 21 | 173.979 | 7 | 1.72916 / 54.7 | element 12, asphere |
| 22 | -25.987 | 1 | air | asphere |
| 23 | -178.318 | 2.5 | 1.69931 / 56.2 | element 13 |
| 24 | -59.74 | 1 | air |  |
| 25 | -58.367 | 3.31 | 1.43905 / 91.6 | element 14 |
| 26 | -32.197 | 0.05 | air |  |
| 27 | -82.503 | 1.5 | 2.0008 / 26.7 | element 15, asphere |
| 28 | 100.837 | 2.5 | air |  |
| 29 | 106.587 | 1.5 | 1.92446 / 32.5 | element 16 |
| 30 | 50.959 | 14.11 | air |  |
| 31 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -7.03552E-07 | -1.30963E-09 | -1.62727E-12 | 6.39993E-16 |
| 18 | 0 | 3.58432E-06 | 4.49747E-09 | 1.82768E-11 | 0 |
| 21 | 0 | -1.74935E-06 | 1.0169E-08 | 0 | 0 |
| 22 | 0 | 1.11204E-05 | -5.64019E-09 | 4.10298E-11 | 0 |
| 27 | 0.906819 | -9.33448E-06 | -1.57371E-08 | -1.04393E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.98 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.17 | mm | 0.0647 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.73 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.8056): the printed height is that without distortion.
