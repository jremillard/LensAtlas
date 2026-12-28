# Camera lens, 10 elements, 33.761 mm, f/3.6

- lens: US12817152B2/example-8
- source: US12817152B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.761
- f_number: 3.6
- half_field_deg: 38.67
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 33.761 mm at f/3.6, with a half field of
38.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.50332 | 0.7 | 1.48749 / 70.32 | element 1 |
| 2 | 151.96754 | 1 | air |  |
| 3 | -31.31421 | 0.735 | 1.6727 / 32.18 | element 2 |
| 4 | 59.86854 | 2 | 1.883 / 39.22 | element 3 |
| 5 | -39.30896 | 0.75 | air |  |
| 6 | infinity | 6.314 | air | stop |
| 7 | 18.01723 | 3.409 | 1.883 / 39.22 | element 4 |
| 8 | -55.9863 | 0.635 | 1.62588 / 35.72 | element 5 |
| 9 | 16.9615 | 4.39 | air |  |
| 10 | -9.09622 | 0.831 | 1.80301 / 25.53 | element 6, asphere |
| 11 | -14.70004 | 0.363 | air | asphere |
| 12 | -339.33868 | 6.21 | 1.72188 / 56.63 | element 7 |
| 13 | -16.27352 | 0.1 | air |  |
| 14 | -1163.2265 | 2.5 | 1.43599 / 67.48 | element 8, asphere |
| 15 | -171.46525 | 13.21 | air | asphere |
| 16 | -24.99979 | 1 | 1.90714 / 33.1 | element 9 |
| 17 | -114.71453 | 0.1 | air |  |
| 18 | 280.7744 | 5 | 1.883 / 39.22 | element 10 |
| 19 | -90.75729 | 6.642 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 5.6320957E-04 | -2.0452826E-06 | 7.1309391E-09 | 3.7223342E-10 | -1.5588048E-12 | 7.2333023E-14 | -2.3240405E-15 |
| 11 | -1.15872803 | 4.1884206E-04 | -2.788807E-06 | 1.53515E-08 | 2.7673803E-11 | -1.1360137E-12 | -1.4226319E-15 | 9.9767526E-17 |
| 14 | 0 | -6.6148475E-05 | 7.1790965E-07 | -1.1502209E-09 | -1.5690492E-12 | -1.4288534E-15 | 0 | 0 |
| 15 | 0 | -2.6367795E-05 | 3.2129851E-07 | -1.9400933E-10 | 8.3615932E-13 | -1.0051007E-14 | 0 | 0 |

| surface | A18 |
|---|---|
| 10 | 2.2905827E-17 |
| 11 | -3.4177677E-19 |
| 14 | 0 |
| 15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.761 | mm | 0.135 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.642 | mm | 0.0266 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
