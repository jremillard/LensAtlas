# Camera lens, 19 elements, 32.028 mm, f/1.04

- lens: US12287457B2/table-1
- source: US12287457B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.028
- f_number: 1.04
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
19 elements and 2 aspheric surfaces. The focal length is 32.028 mm at f/1.04, with a half field of
24.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -375.48753 | 2 | 1.51633 / 64.14 | element 1 |
| 2 | 41.61374 | 12.442 | air |  |
| 3 | -50.77397 | 1.85 | 1.8061 / 40.93 | element 2 |
| 4 | 751.41459 | 11.33 | 1.755 / 52.32 | element 3 |
| 5 | -74.65707 | 0.939 | air |  |
| 6 | 247.91657 | 6.789 | 1.8515 / 40.78 | element 4 |
| 7 | -93.10744 | 2.01 | 1.69895 / 30.13 | element 5 |
| 8 | -132.38227 | 1 | air |  |
| 9 | -622.93948 | 6.109 | 1.71848 / 55.58 | element 6 |
| 10 | -68.47115 | 1.6 | 1.73622 / 28.43 | element 7 |
| 11 | 106.96983 | 0.723 | air |  |
| 12 | 139.78186 | 6.51 | 1.67471 / 57.76 | element 8 |
| 13 | -144.98029 | 0.162 | air |  |
| 14 | -677.05462 | 2 | 1.78174 / 25.91 | element 9 |
| 15 | 469.19581 | 0.15 | air |  |
| 16 | 126.78629 | 4.153 | 1.62741 / 60.1 | element 10 |
| 17 | 394.6849 | 0.101 | air |  |
| 18 | 47.91818 | 7.151 | 1.98613 / 16.48 | element 11 |
| 19 | 184.56988 | 0.25 | air |  |
| 20 | 34.67041 | 11.884 | 1.79337 / 48.66 | element 12 |
| 21 | -83.57508 | 1.01 | 1.71207 / 29.4 | element 13 |
| 22 | 74.94803 | 0.6 | air |  |
| 23 | 104.76893 | 1.3 | 1.95906 / 17.47 | element 14 |
| 24 | 22.74495 | 7 | air |  |
| 25 | infinity | 10.006 | air | stop |
| 26 | -16.73226 | 1.7 | 1.68948 / 31.02 | element 15, asphere |
| 27 | -27.38218 | 0.1 | air | asphere |
| 28 | 110.45346 | 6.951 | 1.883 / 39.22 | element 16 |
| 29 | -20.37452 | 1.22 | 1.69895 / 30.13 | element 17 |
| 30 | 175.14157 | 5.684 | 1.816 / 46.62 | element 18 |
| 31 | -30.64835 | 1.5 | air |  |
| 32 | -125.00429 | 1.3 | 1.48749 / 70.24 | element 19 |
| 33 | infinity | 11.001 | air |  |
| 34 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 35 | infinity | 1.31 | air |  |
| 36 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 37 | infinity | 1.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 26 | 0 | 1.0918413E-04 | -3.9247588E-07 | 5.6253829E-09 | -1.5368868E-10 | 2.6112443E-12 | -2.6476673E-14 | 1.5967794E-16 |
| 27 | 0 | 1.1221929E-04 | -4.5041583E-08 | -1.3422782E-08 | 4.4663683E-10 | -8.3275411E-12 | 9.2612242E-14 | -6.0654418E-16 |

| surface | A18 | A20 |
|---|---|---|
| 26 | -5.2941766E-19 | 7.4321084E-22 |
| 27 | 2.1589277E-18 | -3.2224891E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.028 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
