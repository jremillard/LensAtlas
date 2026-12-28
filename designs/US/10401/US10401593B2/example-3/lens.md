# Camera lens, 9 elements, 12.306 mm, f/1.84

- lens: US10401593B2/example-3
- source: US10401593B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.306
- f_number: 1.84
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 12.306 mm at f/1.84, with a half field of 24.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.73454 | 1.11 | 1.59551 / 39.24 | element 1 |
| 2 | 9.64308 | 2.04 | air |  |
| 3 | 20.4845 | 2.5 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 8.19082 | 8.77 | air | asphere |
| 5 | 27.23557 | 4.17 | 1.8515 / 40.78 | element 3 |
| 6 | -20.413 | 1.01 | 1.51742 / 52.43 | element 4 |
| 7 | 88.853 | 9.45 | air |  |
| 8 | infinity | 1.37 | air | stop |
| 9 | 20.26847 | 3.34 | 1.7725 / 49.6 | element 5 |
| 10 | -108.91135 | 1.18 | air |  |
| 11 | -126.4338 | 1 | 1.84666 / 23.78 | element 6 |
| 12 | 15.62501 | 1 | air |  |
| 13 | infinity | 3.94 | 1.618 / 63.33 | element 7 |
| 14 | -8.985 | 1.03 | 1.90366 / 31.31 | element 8 |
| 15 | -15.87346 | 0.1 | air |  |
| 16 | 31.12171 | 2.88 | 1.8515 / 40.78 | element 9 |
| 17 | -76.58322 | 13 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.6263033E-20 | 3.5305882E-05 | 3.2705589E-05 | -7.3658249E-06 | -1.5872361E-06 | 5.5719112E-07 | 4.0471616E-08 |
| 4 | 0 | -1.110223E-17 | -5.3210953E-04 | 6.3786863E-04 | -3.0356011E-04 | 3.3124536E-05 | 1.8304262E-05 | -5.5971025E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.1871851E-08 | -5.5704902E-10 | 5.0481547E-10 | 3.5594429E-12 | -7.1360026E-12 | 2.9234711E-16 | 6.0895269E-14 |
| 4 | -1.4426568E-07 | 2.303363E-07 | -1.3655257E-08 | -4.6423062E-09 | 4.6748243E-10 | 5.0558942E-11 | -6.5344225E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.2400796E-16 | -2.8838813E-16 | 4.6235585E-19 | 5.8223035E-19 |
| 4 | -2.8597951E-13 | 4.3484212E-14 | 6.6017355E-16 | -1.1329876E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.306 | mm | 0.0492 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
