# Camera lens, 15 elements, 29.906 mm, f/1.03

- lens: US11841486B2/example-15
- source: US11841486B2
- example: Example 15, TABLE-US-00054 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.906
- f_number: 1.03
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements and 2 aspheric surfaces. The focal length is 29.906 mm at f/1.03, with a half field of
25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 642.9586 | 5.882 | 2.00001 / 16.89 | element 1 |
| 2 | -164.66697 | 1.863 | air |  |
| 3 | -99.52183 | 2 | 1.61064 / 54.41 | element 2 |
| 4 | 33.83357 | 15.951 | air |  |
| 5 | -47.6818 | 1.86 | 1.70668 / 31.21 | element 3 |
| 6 | 51.06375 | 13.761 | 1.98542 / 25.79 | element 4 |
| 7 | -87.22549 | 0.2 | air |  |
| 8 | 126.67025 | 12.325 | 1.72259 / 55.37 | element 5 |
| 9 | -47.54495 | 2.02 | 1.97455 / 17.92 | element 6 |
| 10 | -275.2742 | 0.1 | air |  |
| 11 | 171.98328 | 5.821 | 1.43875 / 94.66 | element 7 |
| 12 | -113.39789 | 0.01 | air |  |
| 13 | 46.43027 | 5.041 | 1.59522 / 67.73 | element 8 |
| 14 | 84.61748 | 6.5 | air |  |
| 15 | 55.77297 | 4 | 2 / 15 | element 9 |
| 16 | 202.80478 | 0.605 | air |  |
| 17 | 27.63715 | 8.988 | 1.58689 / 61.66 | element 10 |
| 18 | -134.09655 | 1.55 | 1.85789 / 22.11 | element 11 |
| 19 | 19.09448 | 5.638 | air |  |
| 20 | infinity | 5.927 | air | stop |
| 21 | -28.037 | 1.5 | 1.89872 / 28.11 | element 12, asphere |
| 22 | -44.46753 | 1.25 | air | asphere |
| 23 | -96.25411 | 6.671 | 1.74032 / 53.97 | element 13 |
| 24 | -23.20962 | 0.5 | air |  |
| 25 | 63.33337 | 6 | 1.90048 / 37.95 | element 14 |
| 26 | -32.84508 | 1.31 | 1.47999 / 58.75 | element 15 |
| 27 | 33.51612 | 11.9 | air |  |
| 28 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 21 | 0 | -5.0827829E-05 | -1.1853379E-07 | 9.4795512E-09 | -2.7750209E-10 | 5.849073E-12 | -7.6027021E-14 | 5.7225628E-16 |
| 22 | 0 | -2.1426467E-05 | -4.7548185E-08 | 5.2403072E-09 | -1.0968658E-10 | 2.027744E-12 | -2.5419242E-14 | 1.8641103E-16 |

| surface | A18 | A20 |
|---|---|---|
| 21 | -2.2972054E-18 | 3.8030548E-21 |
| 22 | -7.2476475E-19 | 1.1546366E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.906 | mm | 0.12 | printed | TABLE-US-00054 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
