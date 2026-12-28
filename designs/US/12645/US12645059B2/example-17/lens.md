# Zoom lens, 13 elements, 17.458 to 34.916 mm, f/4.09

- lens: US12645059B2/example-17
- source: US12645059B2
- example: Example 17, TABLE-US-00049 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.458 to 34.916
- f_number: 4.09
- half_field_deg: 54.3 to 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 17.458 to 34.916
mm at f/4.09, with a half field of 54.3 to 31.2 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.458 | 4.09 | 54.3 | 19.458 | 7.572 | 2.034 | 0.476 | 9.35 |
| 2 | 25.787 | 4.09 | 40.5 | 10.76 | 6.847 | 4.189 | 0.091 | 17.004 |
| 3 | 34.916 | 4.09 | 31.2 | 9.26 | 0.293 | 5.946 | 0.372 | 23.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.99776 | 1.02 | 1.82941 / 46.05 | element 1 |
| 2 | 19.03929 | 5.418 | air |  |
| 3 | 55.94377 | 1.75 | 1.82991 / 46 | element 2, asphere |
| 4 | 19.23079 | d4 | air | asphere |
| 5 | -25.90483 | 1.1 | 1.51602 / 62.11 | element 3 |
| 6 | 75.20017 | 3.555 | 1.90366 / 31.34 | element 4 |
| 7 | -47.28956 | d7 | air |  |
| 8 | 24.96021 | 2.29 | 1.6393 / 44.87 | element 5 |
| 9 | 75.46798 | 13.667 | air |  |
| 10 | 17.58103 | 0.8 | 1.83164 / 45.82 | element 6 |
| 11 | 11.9506 | 4.934 | 1.53775 / 74.7 | element 7 |
| 12 | -56.11337 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 979.95384 | 2 | 2 / 22.22 | element 8, asphere |
| 15 | 30.7381 | 0.266 | air | asphere |
| 16 | 26.3697 | 6.627 | 1.497 / 81.54 | element 9 |
| 17 | -12.9162 | d17 | air |  |
| 18 | -27.90914 | 2.157 | 2 / 22.76 | element 10 |
| 19 | 42.83071 | 2.371 | air |  |
| 20 | 42.83071 | 5.576 | 2.00178 / 19.32 | element 11, asphere |
| 21 | -20.18573 | 1.48 | air | asphere |
| 22 | -17.77054 | 1 | 1.9107 / 37.73 | element 12 |
| 23 | 38.19506 | 5.775 | air |  |
| 24 | 52.24078 | 3.285 | 1.51742 / 52.43 | element 13 |
| 25 | 283.19447 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -17.382494 | 5.19113E-05 | -1.9918278E-07 | 6.6692993E-10 | -1.1957382E-12 | 8.3676163E-16 | 0 | 0 |
| 4 | -0.87013274 | 5.6379457E-05 | -8.6780997E-08 | 2.2405873E-11 | 2.7719699E-12 | -6.8747257E-15 | 0 | 0 |
| 14 | 0 | -1.0165133E-04 | -3.5165575E-07 | -1.951949E-11 | -9.3308666E-11 | 8.1434768E-13 | 0 | 0 |
| 15 | 0 | -3.484175E-05 | -9.3868369E-08 | 1.3567529E-09 | -5.5417309E-11 | 6.3210387E-13 | 0 | 0 |
| 20 | 0 | -3.1705697E-06 | 5.7045455E-08 | 3.2941508E-10 | -3.3326125E-12 | 1.8743488E-16 | 3.6097124E-16 | -2.2405974E-18 |
| 21 | 0 | 4.7581627E-06 | 2.8798346E-08 | 3.5494761E-10 | -1.372796E-12 | -1.2372923E-14 | 4.8251101E-16 | -2.7693429E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.458 | mm | 0.0698 | printed | TABLE-US-00049 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.35 | mm | 0.0374 | printed | TABLE-US-00049 or the text next to it |
| f_2 | focal length | position 2 | 25.787 | mm | 0.103 | printed | TABLE-US-00049 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.004 | mm | 0.068 | printed | TABLE-US-00049 or the text next to it |
| f_3 | focal length | position 3 | 34.916 | mm | 0.14 | printed | TABLE-US-00049 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.02 | mm | 0.0921 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
