# Camera lens, 19 elements, 1 mm, f/1.66

- lens: US9323033B2/example-3
- source: US9323033B2
- example: Example 3, TABLE-US-00007 in text.md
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
| 1 | 47.4096 | 0.52 | 1.80518 / 25.42 | element 1 |
| 2 | 13.2276 | 2.27 | 1.497 / 81.54 | element 2 |
| 3 | -109.3394 | 0.02 | air |  |
| 4 | 24.1568 | 1.05 | 1.497 / 81.54 | element 3 |
| 5 | -322.5301 | 0.02 | air |  |
| 6 | 9.7071 | 1.22 | 1.804 / 46.58 | element 4 |
| 7 | 25.7766 | 0.21 | air |  |
| 8 | 14.428 | 0.19 | 1.883 / 40.76 | element 5 |
| 9 | 1.853 | 1.07 | air |  |
| 10 | -6.0249 | 0.17 | 1.883 / 40.76 | element 6 |
| 11 | 8.4718 | 0.02 | air |  |
| 12 | 4.1383 | 1.03 | 1.84661 / 23.78 | element 7 |
| 13 | -4.4428 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 36.822 | 9.73 | air |  |
| 15 | infinity | 0.52 | air | stop |
| 16 | -11560.0412 | 1.06 | 1.80809 / 22.76 | element 9 |
| 17 | -2.9546 | 0.47 | 1.83481 / 42.73 | element 10 |
| 18 | 6.1754 | 0.12 | air |  |
| 19 | 5.4851 | 1.01 | 1.58313 / 59.46 | element 11, asphere |
| 20 | -30.8703 | 0.35 | air | asphere |
| 21 | 6.4985 | 0.21 | 1.85026 / 32.27 | element 12 |
| 22 | 3.635 | 1.28 | 1.51823 / 58.9 | element 13 |
| 23 | -10.431 | 0.35 | air |  |
| 24 | -11.0019 | 0.47 | 1.90366 / 31.32 | element 14 |
| 25 | -119.6109 | 2.09 | air |  |
| 26 | 14.7558 | 1.19 | 1.48749 / 70.23 | element 15 |
| 27 | -4.4427 | 0.22 | 1.92286 / 20.88 | element 16 |
| 28 | -8.7698 | 0.12 | air |  |
| 29 | 7.4432 | 1.45 | 1.58313 / 59.46 | element 17, asphere |
| 30 | -5.4735 | 0.36 | air | asphere |
| 31 | -6.3357 | 0.23 | 1.83481 / 42.73 | element 18 |
| 32 | 6.3453 | 1.3 | 1.61293 / 37 | element 19 |
| 33 | -4.7796 | 2.39 | air |  |
| 34 | infinity | 4.92 | 1.70155 / 41.1 |  |
| 35 | infinity | 1.58 | 1.51632 / 64 |  |
| 36 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 19 | -10.4414576 | 6.301119E-06 | 7.7461405E-03 | 5.6935686E-04 | -2.0333023E-03 | 2.0139162E-03 | -2.2242185E-03 | 9.7664316E-04 |
| 20 | -1.14674591 | -6.0685373E-05 | 6.142608E-04 | -2.4989111E-03 | 5.3091258E-03 | -6.2156287E-03 | 3.5407743E-03 | -1.0919031E-04 |
| 29 | -3.417927 | 8.5847683E-07 | -2.2680531E-04 | 1.2348659E-03 | -9.3205475E-04 | 2.0945628E-04 | 3.5398093E-05 | 4.9122819E-05 |
| 30 | -2.4812376 | 1.8117393E-07 | 2.5707788E-04 | 4.197653E-05 | -1.8822174E-05 | 2.8981098E-05 | -2.5230538E-05 | 1.3242232E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 19 | 7.6768163E-04 | -1.2462783E-03 | 6.8476656E-04 | -1.5066669E-04 | -1.4194123E-05 | 1.3394577E-05 | -1.8934929E-06 |
| 20 | -8.255264E-04 | 1.3173181E-06 | 4.5402504E-04 | -2.5825752E-04 | 4.7088359E-05 | 2.8765524E-06 | -1.3924124E-06 |
| 29 | -5.3513153E-05 | -8.6108485E-08 | 1.5944685E-05 | -7.9911995E-06 | 1.9136393E-06 | -2.4656927E-07 | 1.4111781E-08 |
| 30 | -2.7448912E-06 | -1.085226E-06 | 9.1852957E-07 | -2.4549231E-07 | 1.7262141E-08 | 4.0849411E-09 | -6.4810109E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
