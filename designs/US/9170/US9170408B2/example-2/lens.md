# Camera lens, 17 elements, 1 mm, f/1.66

- lens: US9170408B2/example-2
- source: US9170408B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.66
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Zoom lens having four lens groups and imaging
device using same". It has 17 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.66,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2463.9383 | 0.55 | 1.84666 / 23.78 | element 1 |
| 2 | 12.6248 | 2.74 | 1.497 / 81.54 | element 2 |
| 3 | -54.5868 | 0.02 | air |  |
| 4 | 15.7172 | 1.43 | 1.85135 / 40.1 | element 3 |
| 5 | 125.379 | 0.02 | air |  |
| 6 | 10.8816 | 1.17 | 1.83481 / 42.73 | element 4 |
| 7 | 26.4713 | 0.22 | air |  |
| 8 | 14.4629 | 0.2 | 1.83481 / 42.73 | element 5 |
| 9 | 1.8758 | 1.26 | air |  |
| 10 | -6.9358 | 0.18 | 1.83481 / 42.73 | element 6 |
| 11 | 7.1652 | 0.29 | air |  |
| 12 | 4.6115 | 1.11 | 1.7552 / 27.51 | element 7 |
| 13 | -4.6554 | 0.02 | air |  |
| 14 | -7.1235 | 0.18 | 1.83481 / 42.73 | element 8 |
| 15 | 5.6071 | 0.54 | 1.84666 / 23.78 | element 9 |
| 16 | 14.6307 | 9.41 | air |  |
| 17 | infinity | 1.23 | air | stop |
| 18 | 5.6821 | 1.31 | 1.7495 / 35.04 | element 10 |
| 19 | -2.74 | 0.2 | 1.7725 / 49.6 | element 11 |
| 20 | 5.4384 | 0.72 | air |  |
| 21 | 6.046 | 0.4 | 1.85026 / 32.27 | element 12 |
| 22 | 11.6973 | 0.02 | air |  |
| 23 | 8.9605 | 0.22 | 1.84666 / 23.78 | element 13 |
| 24 | 3.2332 | 0.77 | 1.59522 / 67.74 | element 14 |
| 25 | 16.9347 | 1.87 | air |  |
| 26 | 4.1758 | 0.72 | 1.61772 / 49.81 | element 15 |
| 27 | -66.7876 | 0.2 | 1.84666 / 23.78 | element 16 |
| 28 | 5.3276 | 0.22 | air |  |
| 29 | 4.8676 | 0.87 | 1.56867 / 58.5 | element 17, asphere |
| 30 | -5.4878 | 0.49 | air | asphere |
| 31 | infinity | 5.95 | 1.51632 / 64 |  |
| 32 | infinity | 0 | 1.51632 / 64 |  |
| 33 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 29 | -6.2869077 | -1.0844255E-05 | 8.2759477E-04 | 4.6745622E-03 | -2.598356E-03 | -5.0763555E-03 | 7.7142091E-03 | -3.9933274E-03 |
| 30 | -3.5445616 | -3.2772618E-07 | -1.5184073E-03 | -2.5744063E-04 | 2.6007514E-04 | -2.692139E-04 | 1.4617047E-04 | -4.4678779E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 29 | -1.3910294E-06 | 8.4310867E-04 | -9.9767685E-06 | -4.7563736E-04 | 3.2918184E-04 | -9.6845844E-05 | 1.1049226E-05 |
| 30 | -4.682655E-05 | 3.7357299E-05 | 2.0973727E-05 | -4.1913875E-05 | 2.4430891E-05 | -6.6835189E-06 | 7.31088E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
