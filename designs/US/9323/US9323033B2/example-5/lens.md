# Camera lens, 19 elements, 1 mm, f/1.66

- lens: US9323033B2/example-5
- source: US9323033B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.66
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 19
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.66, with a half field of 36.9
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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3985 | 0.52 | 1.80518 / 25.42 | element 1 |
| 2 | 13.0658 | 2.24 | 1.497 / 81.54 | element 2 |
| 3 | -103.1687 | 0.02 | air |  |
| 4 | 23.0443 | 1.06 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 0.02 | air |  |
| 6 | 9.6669 | 1.23 | 1.804 / 46.58 | element 4 |
| 7 | 25.8783 | 0.21 | air |  |
| 8 | 14.3518 | 0.19 | 1.883 / 40.76 | element 5 |
| 9 | 1.8489 | 1.08 | air |  |
| 10 | -6.1515 | 0.17 | 1.883 / 40.76 | element 6 |
| 11 | 8.4209 | 0.02 | air |  |
| 12 | 4.0719 | 1.02 | 1.84661 / 23.78 | element 7 |
| 13 | -4.0719 | 0.18 | 1.83481 / 42.73 | element 8 |
| 14 | 29.4407 | 9.72 | air |  |
| 15 | infinity | 0.52 | air | stop |
| 16 | infinity | 1.06 | 1.80809 / 22.76 | element 9 |
| 17 | -2.9547 | 0.46 | 1.83481 / 42.73 | element 10 |
| 18 | 6.1645 | 0.12 | air |  |
| 19 | 5.5355 | 1.02 | 1.58313 / 59.46 | element 11, asphere |
| 20 | -29.4665 | 0.35 | air | asphere |
| 21 | 6.5607 | 0.21 | 1.85026 / 32.27 | element 12 |
| 22 | 3.7333 | 1.24 | 1.51823 / 58.9 | element 13 |
| 23 | -10.7349 | 0.35 | air |  |
| 24 | -11.0626 | 0.47 | 1.90366 / 31.32 | element 14 |
| 25 | -116.1853 | 2.1 | air |  |
| 26 | 14.5581 | 1.19 | 1.48749 / 70.23 | element 15 |
| 27 | -4.4248 | 0.22 | 1.92286 / 20.88 | element 16 |
| 28 | -8.8263 | 0.12 | air |  |
| 29 | 7.4027 | 1.46 | 1.58313 / 59.46 | element 17, asphere |
| 30 | -5.4781 | 0.36 | air | asphere |
| 31 | -6.3354 | 0.23 | 1.83481 / 42.73 | element 18 |
| 32 | 6.3354 | 1.3 | 1.61293 / 37 | element 19 |
| 33 | -4.7675 | 2.39 | air |  |
| 34 | infinity | 4.92 | 1.70155 / 41.1 |  |
| 35 | infinity | 1.58 | 1.51632 / 64 |  |
| 36 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 19 | -10.4426953 | 4.8460167E-08 | 7.7034108E-03 | 6.7527932E-06 | -5.2422972E-04 | -4.7376882E-04 | 1.5389688E-04 | 2.4329643E-04 |
| 20 | -1.14511685 | -7.9453365E-07 | -1.2117326E-04 | 9.6892585E-04 | -3.1309167E-03 | 5.3985799E-03 | -5.3448432E-03 | 2.9236393E-03 |
| 29 | -3.4189677 | 1.0371396E-07 | -2.3512464E-04 | 1.2142281E-03 | -8.4563489E-04 | 6.7503762E-05 | 1.7498575E-04 | -3.0378715E-05 |
| 30 | -2.482765 | 6.7539606E-08 | 2.5933557E-04 | 4.2723711E-05 | -5.478564E-06 | 9.6153722E-06 | -8.3475045E-06 | 5.5453258E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 19 | -2.0141894E-04 | 4.4337755E-05 | 4.8302772E-05 | -5.8350259E-05 | 2.8899233E-05 | -7.0672907E-06 | 6.9986406E-07 |
| 20 | -6.6454325E-04 | -4.9785063E-05 | -3.3958655E-05 | 8.8759532E-05 | -4.1469155E-05 | 7.97905E-06 | -5.4817106E-07 |
| 29 | -4.154168E-05 | 2.0122319E-05 | -3.1687705E-06 | 6.2972081E-07 | -3.4835154E-07 | 8.4777191E-08 | -6.9521803E-09 |
| 30 | -2.7479561E-06 | 1.1437219E-06 | -4.4551937E-07 | 1.5278838E-07 | -3.8250277E-08 | 5.7428089E-09 | -3.7904178E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
