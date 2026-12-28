# Camera lens, 13 elements, 35.006 mm, f/1.45

- lens: US11500184B2/example-3
- source: US11500184B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.006
- f_number: 1.45
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 2 aspheric surfaces. The focal length is 35.006 mm at f/1.45, with a half field of
22.1 degrees.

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
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -510.4 | 1.5 | 1.48749 / 70.24 | element 1 |
| 2 | 35.93 | 8.21 | air |  |
| 3 | -36.27 | 5.05 | 1.43875 / 94.66 | element 2 |
| 4 | -21.54 | 2.31 | 1.881 / 40.14 | element 3 |
| 5 | -28.34 | 0.2 | air |  |
| 6 | 29.26 | 6.66 | 1.7725 / 49.6 | element 4 |
| 7 | -697.47 | 0.2 | air |  |
| 8 | 24.71 | 7.83 | 1.43875 / 94.66 | element 5 |
| 9 | -53.16 | 1.35 | 1.60342 / 38.03 | element 6 |
| 10 | 17.17 | 0.26 | air |  |
| 11 | 18.11 | 2.55 | 1.881 / 40.14 | element 7 |
| 12 | 25.13 | 3.19 | air |  |
| 13 | infinity | 8.09 | air | stop |
| 14 | -10.96 | 1.32 | 1.51633 / 64.06 | element 8, asphere |
| 15 | -17.96 | 0.34 | air | asphere |
| 16 | -32.27 | 4.96 | 1.43875 / 94.66 | element 9 |
| 17 | -9.78 | 1 | 1.56732 / 42.82 | element 10 |
| 18 | -18.48 | 0.2 | air |  |
| 19 | 59.22 | 1 | 1.84666 / 23.78 | element 11 |
| 20 | 25.79 | 6.51 | 1.83481 / 42.72 | element 12 |
| 21 | -26.65 | 2.71 | air |  |
| 22 | -26.64 | 1.35 | 1.48749 / 70.24 | element 13 |
| 23 | 83.33 | 10 | air |  |
| 24 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.9 | -8.7852274E-04 | 1.1830726E-03 | -3.63943E-04 | 3.9893378E-05 | 2.214085E-05 | -9.9364056E-06 | 1.6184408E-06 |
| 15 | -0.9 | -8.7182795E-04 | 1.287295E-03 | -5.4177602E-04 | 2.071241E-04 | -5.4021371E-05 | 3.9359201E-06 | 4.3626073E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 14 | -1.3589772E-07 | 2.5454048E-08 | -7.3451369E-09 | 1.4333375E-09 | -3.4127397E-10 | 7.7083367E-11 | -9.6610305E-12 |
| 15 | -2.5041055E-06 | 7.5372037E-07 | -1.5425259E-07 | 2.4698095E-08 | -3.5564611E-09 | 4.6872863E-10 | -4.8526561E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 14 | 3.9788185E-13 | 3.4611154E-14 | -4.268374E-15 | 1.2909334E-16 |
| 15 | 3.2303315E-12 | -1.0142566E-13 | -5.7764462E-16 | 8.920107E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.006 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.836 | mm | 0.0513 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
