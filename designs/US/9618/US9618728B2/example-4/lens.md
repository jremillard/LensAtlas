# Camera lens, 13 elements, 51.51 mm, f/2.87

- lens: US9618728B2/example-4
- source: US9618728B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.51
- f_number: 2.87
- half_field_deg: 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 51.51 mm at f/2.87, with a half field
of 15.8 degrees.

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
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 407.0539 | 1.26 | 1.84666 / 23.78 | element 1 |
| 2 | 21.9999 | 6.14 | 1.59522 / 67.74 | element 2 |
| 3 | -56.5029 | 0.1 | air |  |
| 4 | 23.9551 | 4 | 1.7725 / 49.47 | element 3, asphere |
| 5 | -233.9538 | 1.6 | air |  |
| 6 | -77.7 | 1.1 | 1.83441 / 37.28 | element 4 |
| 7 | 20 | 2.44 | air | asphere |
| 8 | -64.1789 | 0.94 | 1.51742 / 52.43 | element 5 |
| 9 | 25.1498 | 2.3 | 2.00272 / 19.32 | element 6 |
| 10 | 61.722 | 8.58 | air |  |
| 11 | 224.9631 | 3.15 | 2.00272 / 19.32 | element 7 |
| 12 | -47.2617 | 2.87 | air |  |
| 13 | infinity | 14.81 | air | stop |
| 14 | -46.6689 | 2.1 | 2.001 / 29.13 | element 8 |
| 15 | -34.9986 | 0.1 | air |  |
| 16 | 62.1747 | 3.94 | 1.72916 / 54.68 | element 9 |
| 17 | -23.4844 | 0.95 | 1.80809 / 22.76 | element 10 |
| 18 | 31.2044 | 1.5 | air |  |
| 19 | 36.7378 | 3.07 | 2.001 / 29.13 | element 11 |
| 20 | -102.4158 | 1.7 | air |  |
| 21 | -105.5617 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | 36.7534 | 2.8 | air |  |
| 23 | 48.79 | 2.4 | 1.5168 / 64.2 | element 13 |
| 24 | 200 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 24.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.4730542 | -2.2999703E-05 | -1.7559895E-06 | -5.4519393E-06 | 8.2498736E-07 | -3.4850088E-08 | -5.4610562E-09 | 1.4387583E-10 |
| 7 | -1.36681482 | -3.6110268E-05 | 3.3043949E-05 | -4.6527128E-06 | 2.2954242E-07 | 5.1865808E-08 | -3.5539331E-09 | -7.0922502E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 4.7713075E-11 | 2.8085693E-12 | -2.9992785E-13 | -6.3489108E-14 | -2.4604006E-16 | 8.9980507E-16 | -4.3024936E-17 |
| 7 | 3.0550926E-11 | 9.1698822E-12 | -6.3291954E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.51 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
