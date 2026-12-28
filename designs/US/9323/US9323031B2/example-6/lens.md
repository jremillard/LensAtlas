# Wide-angle lens, 7 elements, 2.11 mm, f/2.3

- lens: US9323031B2/example-6
- source: US9323031B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.3
- half_field_deg: 54.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.11 mm at f/2.3, with a half field of
54.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.1777 | 1.09 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 3.988 | 1.3 | air | asphere |
| 3 | 8.9022 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 2.4883 | 1.08 | air |  |
| 5 | 17.0253 | 2.57 | 1.92286 / 20.88 | element 3 |
| 6 | -17.0253 | 0.59 | air |  |
| 7 | 6.847 | 1.14 | 1.92286 / 20.88 | element 4 |
| 8 | 3.3467 | 0.11 | air |  |
| 9 | 4.0003 | 2.83 | 1.66739 / 51.47 | element 5 |
| 10 | -4.0003 | 0.1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 5.0756 | 2.41 | 1.497 / 81.54 | element 6 |
| 13 | -5.0756 | 0.17 | air |  |
| 14 | -3.613 | 0.8 | 1.95906 / 17.47 | element 7 |
| 15 | -6.3912 | 1.3 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.618167E-02 | -6.990582E-03 | 1.002364E-02 | -7.285379E-03 | 2.267006E-03 | -1.055025E-04 | -2.401201E-05 |
| 2 | 0 | 2.098076E-02 | -6.313129E-03 | 9.827392E-03 | -1.627143E-02 | 1.462165E-02 | 6.470903E-03 | -1.80791E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -4.225094E-05 | 1.378468E-05 | 6.738161E-08 | -7.366189E-08 | -1.412619E-07 | 3.730547E-08 | -1.060881E-08 |
| 2 | 8.288594E-03 | -6.38562E-04 | 1.689505E-03 | -1.711072E-03 | 8.36284E-05 | 3.211565E-04 | -5.588769E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 3.544318E-09 | -5.43118E-10 | 2.304405E-11 | 8.470596E-13 |
| 2 | -3.361337E-05 | 1.20868E-05 | -8.495063E-07 | -6.07911E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.58 | mm | 0.0103 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
