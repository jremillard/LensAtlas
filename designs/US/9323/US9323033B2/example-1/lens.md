# Camera lens, 19 elements, 1 mm, f/1.66

- lens: US9323033B2/example-1
- source: US9323033B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.66
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 19
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.66, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.5575 | 0.52 | 1.80518 / 25.42 | element 1 |
| 2 | 14.3128 | 2.37 | 1.497 / 81.54 | element 2 |
| 3 | -59.427 | 0.02 | air |  |
| 4 | 24.2322 | 1.08 | 1.497 / 81.54 | element 3 |
| 5 | 734.3554 | 0.02 | air |  |
| 6 | 9.9476 | 1.11 | 1.804 / 46.58 | element 4 |
| 7 | 25.6487 | 0.21 | air |  |
| 8 | 13.7361 | 0.19 | 1.883 / 40.76 | element 5 |
| 9 | 1.868 | 1.04 | air |  |
| 10 | -6.7792 | 0.17 | 1.883 / 40.76 | element 6 |
| 11 | 7.0903 | 0.02 | air |  |
| 12 | 3.8928 | 1.02 | 1.84661 / 23.78 | element 7 |
| 13 | -4.6854 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 49.3245 | 10.14 | air |  |
| 15 | infinity | 0.47 | air | stop |
| 16 | 24.793 | 0.84 | 1.58313 / 59.46 | element 9, asphere |
| 17 | -5.6525 | 0.2 | air | asphere |
| 18 | -3.8406 | 0.2 | 1.84501 / 43.5 | element 10 |
| 19 | 3.4552 | 1.22 | 1.7821 / 25.89 | element 11 |
| 20 | -8.2959 | 0.79 | air |  |
| 21 | 6.8295 | 0.21 | 1.84501 / 23.34 | element 12 |
| 22 | 4.1092 | 1.22 | 1.48749 / 57.35 | element 13 |
| 23 | -10.5181 | 0.35 | air |  |
| 24 | -8.3564 | 0.38 | 1.84501 / 43.5 | element 14 |
| 25 | -48.8576 | 2.2 | air |  |
| 26 | 10.2132 | 1.2 | 1.54797 / 63.16 | element 15 |
| 27 | -4.3028 | 0.22 | 1.84501 / 22.75 | element 16 |
| 28 | -10.8826 | 0.12 | air |  |
| 29 | 9.2468 | 1.2 | 1.58313 / 59.46 | element 17, asphere |
| 30 | -5.8227 | 0.35 | air | asphere |
| 31 | -6.142 | 0.23 | 1.84293 / 43.71 | element 18 |
| 32 | 6.0096 | 1.29 | 1.64684 / 39.15 | element 19 |
| 33 | -4.782 | 2.39 | air |  |
| 34 | infinity | 4.92 | 1.70155 / 41.1 |  |
| 35 | infinity | 1.58 | 1.51632 / 64 |  |
| 36 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 16 | -15.830907 | 3.2274563E-07 | 3.5241094E-03 | -4.3684296E-04 | -1.1177234E-04 | 2.1091717E-04 | -2.3834841E-04 | 1.5429027E-04 |
| 17 | -7.7784973 | 1.6594979E-06 | -5.391658E-03 | 1.5825505E-03 | -2.6095717E-03 | 1.9344589E-03 | -1.2950272E-03 | 1.275072E-03 |
| 29 | -4.965267 | -7.7009294E-07 | -3.5335231E-04 | 1.5281233E-03 | -1.1570932E-03 | 2.9876758E-05 | 3.3673581E-04 | -9.4220684E-05 |
| 30 | -2.512213 | -5.3665512E-07 | 6.2838405E-04 | -1.6663875E-04 | 6.1665658E-05 | -8.9456155E-05 | 9.0253621E-05 | -5.5210801E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 16 | -3.6189639E-05 | 2.9826322E-06 | -3.6242351E-05 | 4.9841153E-05 | -2.8970549E-05 | 8.2118484E-06 | -9.3787084E-07 |
| 17 | -6.824172E-04 | -1.3949296E-04 | 3.5078613E-04 | -1.8288619E-04 | 4.6889139E-05 | -5.7025755E-06 | 1.8275573E-07 |
| 29 | -4.9077647E-05 | 2.134003E-05 | 1.0727559E-05 | -1.0933248E-05 | 3.9933072E-06 | -7.4014088E-07 | 5.7397779E-08 |
| 30 | 1.6765088E-05 | 2.564816E-06 | -5.0947242E-06 | 2.4337996E-06 | -6.2553309E-07 | 8.7973798E-08 | -5.3506279E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
