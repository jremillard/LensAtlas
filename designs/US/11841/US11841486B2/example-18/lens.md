# Camera lens, 18 elements, 32.025 mm, f/1.03

- lens: US11841486B2/example-18
- source: US11841486B2
- example: Example 18, TABLE-US-00066 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.025
- f_number: 1.03
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 32.025 mm at f/1.03, with a half field of
24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -633.25261 | 2 | 1.59551 / 39.24 | element 1 |
| 2 | 38.00665 | 12.863 | air |  |
| 3 | -54.28519 | 1.85 | 1.801 / 34.97 | element 2 |
| 4 | 95.0085 | 10.922 | 1.713 / 53.87 | element 3 |
| 5 | -67.98194 | 0.1 | air |  |
| 6 | 95.72298 | 6.765 | 2.00272 / 19.32 | element 4 |
| 7 | -251.63874 | 1 | air |  |
| 8 | -246.42407 | 6.991 | 1.801 / 34.97 | element 5 |
| 9 | -53.58723 | 1.61 | 1.69895 / 30.13 | element 6 |
| 10 | 99.80167 | 0.909 | air |  |
| 11 | 137.54054 | 10.681 | 1.62041 / 60.29 | element 7 |
| 12 | -52.34651 | 2.01 | 1.60342 / 38.03 | element 8 |
| 13 | -414.7579 | 0.1 | air |  |
| 14 | 143.20008 | 3.225 | 1.6968 / 55.53 | element 9 |
| 15 | 366.55185 | 0.462 | air |  |
| 16 | 51.74239 | 6.881 | 1.91082 / 35.25 | element 10 |
| 17 | 180.97539 | 0.26 | air |  |
| 18 | 35.24471 | 11.944 | 1.816 / 46.62 | element 11 |
| 19 | -93.14313 | 1.01 | 1.72825 / 28.46 | element 12 |
| 20 | 79.60733 | 0.642 | air |  |
| 21 | 118.00563 | 1.3 | 1.85896 / 22.73 | element 13 |
| 22 | 22.08603 | 7 | air |  |
| 23 | infinity | 10.027 | air | stop |
| 24 | -18.33819 | 1.7 | 1.68948 / 31.02 | element 14, asphere |
| 25 | -31.12948 | 0.1 | air | asphere |
| 26 | 111.28451 | 5.8 | 1.8707 / 40.73 | element 15 |
| 27 | -25.06585 | 1.22 | 1.69895 / 30.13 | element 16 |
| 28 | 182.89249 | 6.206 | 1.816 / 46.62 | element 17 |
| 29 | -28.43888 | 1.5 | air |  |
| 30 | -125.00563 | 1.3 | 1.51742 / 52.43 | element 18 |
| 31 | infinity | 11.118 | air |  |
| 32 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 33 | infinity | 1.317 | air |  |
| 34 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 24 | 0 | 7.6509788E-05 | -1.2736248E-06 | 5.077864E-08 | -1.3097284E-09 | 2.062387E-11 | -2.0059301E-13 | 1.1722812E-15 |
| 25 | 0 | 8.6420274E-05 | -6.0388926E-07 | 1.1474585E-08 | -7.5854198E-11 | -1.633177E-12 | 3.9524334E-14 | -3.5644909E-16 |

| surface | A18 | A20 |
|---|---|---|
| 24 | -3.7566167E-18 | 5.0432936E-21 |
| 25 | 1.5341315E-18 | -2.6183645E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.025 | mm | 0.128 | printed | TABLE-US-00066 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
