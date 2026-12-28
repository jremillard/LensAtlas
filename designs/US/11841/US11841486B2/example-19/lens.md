# Camera lens, 16 elements, 32.017 mm, f/1.03

- lens: US11841486B2/example-19
- source: US11841486B2
- example: Example 19, TABLE-US-00070 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.017
- f_number: 1.03
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements and 2 aspheric surfaces. The focal length is 32.017 mm at f/1.03, with a half field of
24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -158.58566 | 2 | 1.56926 / 62.34 | element 1 |
| 2 | 45.50663 | 11.311 | air |  |
| 3 | -58.28419 | 1.86 | 1.82401 / 23.8 | element 2 |
| 4 | 41.90339 | 13.828 | 1.88018 / 21.34 | element 3 |
| 5 | -101.8151 | 0.1 | air |  |
| 6 | 98.28394 | 8 | 1.99999 / 15 | element 4 |
| 7 | -127.35841 | 0.1 | air |  |
| 8 | -132.35649 | 1.6 | 1.85117 / 22.44 | element 5 |
| 9 | 84.30253 | 1.535 | air |  |
| 10 | 137.70215 | 12.985 | 1.66628 / 58.19 | element 6 |
| 11 | -39.49589 | 2 | 1.86788 / 21.61 | element 7 |
| 12 | -124.45426 | 0.1 | air |  |
| 13 | 73.44245 | 7.449 | 1.82042 / 45.96 | element 8 |
| 14 | -358.81915 | 0 | air |  |
| 15 | 52.607 | 4.584 | 1.7106 / 55.97 | element 9 |
| 16 | 93.76319 | 0.25 | air |  |
| 17 | 35.01559 | 11.718 | 1.816 / 46.62 | element 10 |
| 18 | -112.0249 | 1 | 1.83429 / 23.29 | element 11 |
| 19 | 45.38534 | 0.919 | air |  |
| 20 | 60.40304 | 1.3 | 1.80688 / 24.66 | element 12 |
| 21 | 21.37711 | 7 | air |  |
| 22 | infinity | 10.229 | air | stop |
| 23 | -24.07079 | 1.4 | 1.48001 / 58.75 | element 13 |
| 24 | 352.80309 | 0.1 | air |  |
| 25 | 39.97798 | 8.898 | 1.94001 / 31.43 | element 14 |
| 26 | -30.93442 | 1.21 | 1.76519 / 26.74 | element 15 |
| 27 | 59.03069 | 1 | air |  |
| 28 | 53.18296 | 5.5 | 1.8061 / 40.73 | element 16, asphere |
| 29 | -44.23856 | 11.831 | air | asphere |
| 30 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 31 | infinity | 1.32 | air |  |
| 32 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 28 | 0 | -1.0078045E-05 | -3.5300117E-08 | -8.3277198E-10 | 4.3699816E-11 | -7.6172757E-13 | 6.9072493E-15 | -3.4626193E-17 |
| 29 | 0 | 8.829853E-06 | -1.8081425E-07 | 5.3397794E-09 | -9.6079166E-11 | 1.0902419E-12 | -7.9169687E-15 | 3.6005727E-17 |

| surface | A18 | A20 |
|---|---|---|
| 28 | 9.0691746E-20 | -9.6047967E-23 |
| 29 | -9.3635343E-20 | 1.0660537E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.017 | mm | 0.128 | printed | TABLE-US-00070 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
