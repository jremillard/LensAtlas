# Miniature camera lens, 4 elements, 2.158 mm, f/2.41

- lens: US8817390B2/embodiment-3
- source: US8817390B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.158
- f_number: 2.41
- half_field_deg: 36.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.158 mm at f/2.41, with a half field of 36.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 1.2676 | 0.587 | 1.534622 / 56.1603 | 1 in the patent, element 1, asphere |
| 3 | -1.8129 | 0.2324 | air | 2 in the patent, asphere |
| 4 | -0.5789 | 0.27 | 1.635489 / 23.9114 | 3 in the patent, element 2, asphere |
| 5 | -1.0863 | 0.0814 | air | 4 in the patent, asphere |
| 6 | -2.5675 | 0.4638 | 1.534622 / 56.1603 | 5 in the patent, element 3, asphere |
| 7 | -0.4705 | 0.02 | air | 6 in the patent, asphere |
| 8 | -100 | 0.3 | 1.534622 / 56.1603 | 7 in the patent, element 4, asphere |
| 9 | 0.5424 | 0.28 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.514798 / 54.1983 | 9 in the patent |
| 11 | infinity | 0.4747 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.135E-01 | -1.939E-01 | 5.075E-01 | -1.176E+01 | 0 | 0 | 0 |
| 3 | -41 | -1.232E+00 | 3.398E-01 | 1.356E+00 | -5.494E+00 | 3.441E+00 | 0 | 0 |
| 4 | -0.3501 | 2.837E-01 | -3.272E+00 | 3.821E+01 | -1.1E+02 | 1.208E+02 | 0 | 0 |
| 5 | -2.9019 | 4.75E-02 | 2.188E+00 | -1.284E+01 | 4.564E+01 | -7.967E+01 | 5.049E+01 | 0 |
| 6 | 12.4393 | 3.463E-01 | 1.515E+00 | -9.376E+00 | 2.296E+01 | -2.591E+01 | 1.201E+01 | -3.6E+00 |
| 7 | -4.4632 | -4.38E-01 | 2.61E+00 | -7.169E+00 | 1.207E+01 | -8.519E+00 | -2.458E-01 | 1.742E+00 |
| 8 | 0 | -2.85E-02 | -6.764E-01 | 1.052E+00 | -4.537E-01 | 2.23E-02 | 0 | 0 |
| 9 | -7.6648 | -4.506E-01 | 8.781E-01 | -1.748E+00 | 2.258E+00 | -1.741E+00 | 7.191E-01 | -1.215E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.158 | mm | 0.00863 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.443 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.997 | mm | 0.00798 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.005 | mm | 0.00804 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.73 deg | 1.61 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
