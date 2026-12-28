# Camera lens, 13 elements, 51.12 mm, f/2.87

- lens: US9618728B2/example-5
- source: US9618728B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.12
- f_number: 2.87
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 51.12 mm at f/2.87, with a half field
of 15.9 degrees.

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
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 863.1374 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 21.1333 | 6.04 | 1.603 / 65.44 | element 2 |
| 3 | -59.0877 | 0.1 | air |  |
| 4 | 24.099 | 4 | 1.80139 / 45.45 | element 3, asphere |
| 5 | -202.0278 | 1.6 | air |  |
| 6 | -85.255 | 1.1 | 1.80139 / 45.45 | element 4 |
| 7 | 19.9998 | 2.44 | air | asphere |
| 8 | -61.0941 | 0.94 | 1.51742 / 52.43 | element 5 |
| 9 | 23.9108 | 2.3 | 1.84666 / 23.78 | element 6 |
| 10 | 57.0507 | 8.31 | air |  |
| 11 | 198.2152 | 3.15 | 2.00272 / 19.32 | element 7 |
| 12 | -48.1489 | 2.87 | air |  |
| 13 | infinity | 16.11 | air | stop |
| 14 | -3208.8965 | 2.1 | 1.91082 / 35.25 | element 8 |
| 15 | -60.5432 | 0.1 | air |  |
| 16 | 105.8085 | 3.46 | 1.7725 / 49.6 | element 9 |
| 17 | -21.9424 | 0.95 | 1.84666 / 23.78 | element 10 |
| 18 | 34.072 | 1.5 | air |  |
| 19 | 38.012 | 3.07 | 1.90366 / 31.32 | element 11 |
| 20 | -81.7497 | 1.7 | air |  |
| 21 | -95.879 | 1 | 1.80809 / 22.76 | element 12 |
| 22 | 35.9067 | 3.5 | air |  |
| 23 | 74.8444 | 2 | 1.883 / 40.76 | element 13 |
| 24 | 200.0037 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 23.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.58680617 | -1.2447769E-05 | 5.5607953E-06 | -8.229833E-07 | 5.1383807E-08 | 1.3805599E-09 | -2.3445326E-10 | -7.8513622E-12 |
| 7 | -0.25239113 | -3.0841177E-05 | 9.5268314E-06 | -2.3115475E-06 | -2.1010866E-08 | 1.5789565E-08 | 1.0621441E-09 | -5.0458397E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 9.1487665E-13 | 2.9058233E-14 | 2.654135E-14 | -2.1048379E-15 | -2.7729364E-16 | 2.2689421E-17 | 7.5771641E-22 |
| 7 | -1.5442955E-11 | -1.3002081E-12 | 1.8740459E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.12 | mm | 0.204 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
