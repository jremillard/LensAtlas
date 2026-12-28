# Camera lens, 13 elements, 51.53 mm, f/4.63

- lens: US10095009B2/example-6
- source: US10095009B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.53
- f_number: 4.63
- half_field_deg: 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 51.53 mm at f/4.63, with a half field of 15.4
degrees.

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
- Half field: 15.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.2839 | 4.3 | 1.48749 / 70.23 | element 1 |
| 2 | -750.7105 | 0.1 | air |  |
| 3 | 98.0341 | 1.61 | 1.60342 / 38.03 | element 2 |
| 4 | 42.295 | 6.1 | 1.48749 / 70.23 | element 3 |
| 5 | 464.531 | 13.14 | air |  |
| 6 | -127.1629 | 0.84 | 1.7495 / 35.33 | element 4 |
| 7 | 60.0025 | 1.2 | air |  |
| 8 | -41.2999 | 0.85 | 1.7859 / 44.2 | element 5 |
| 9 | 32.788 | 1.9 | 1.92286 / 18.9 | element 6 |
| 10 | 472.9846 | 20.55 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 35.2293 | 3.5 | 1.65296 / 36.79 | element 7, asphere |
| 13 | 207.5426 | 4.57 | air | asphere |
| 14 | 99.4961 | 4.5 | 1.497 / 81.54 | element 8 |
| 15 | -17.9929 | 0.3 | air |  |
| 16 | 51.7317 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 20.6535 | 6.18 | air |  |
| 18 | 26.3323 | 2 | 1.59282 / 68.63 | element 10 |
| 19 | 89.1617 | 17.24 | air |  |
| 20 | -128.4997 | 2.64 | 1.92286 / 20.88 | element 11 |
| 21 | -52.14 | 0.85 | 1.62299 / 58.16 | element 12 |
| 22 | 26.0849 | 5.93 | air |  |
| 23 | -144.0763 | 4 | 1.61293 / 37 | element 13 |
| 24 | -46.6261 | 17.84 | air |  |
| 25 | infinity | 0.6 | 1.54763 / 54.98 |  |
| 26 | infinity | 0.81 | air |  |
| 27 | infinity | 0.35 | 1.54763 / 54.98 |  |
| 28 | infinity | 0.6 | 1.54763 / 54.98 |  |
| 29 | infinity | 0.6 | 1.54763 / 54.98 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 32 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -2.192971E-05 | -2.6825828E-07 | -1.4041431E-09 | -1.3101658E-11 | 2.0009875E-14 |
| 13 | 0 | 2.4812223E-05 | -2.3807118E-07 | 8.3060405E-10 | -4.3238076E-11 | 2.5906063E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.53 | mm | 0.206 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
