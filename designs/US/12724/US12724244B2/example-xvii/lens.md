# Camera lens, 7 elements, 7.9832 mm, f/1.616

- lens: US12724244B2/example-xvii
- source: US12724244B2
- example: Example XVII, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.9832
- f_number: 1.616
- half_field_deg: 35.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly and
electronic device". It has 7 elements and 2 aspheric surfaces. The focal length is 7.9832 mm at
f/1.616, with a half field of 35.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7827 | 1.5 | 1.57 / 56.13 | element 1 |
| 2 | 6.1348 | 3.8709 | air |  |
| 3 | -8.2394 | 1 | 1.66 / 35.48 | element 2 |
| 4 | 15.4081 | 1.7962 | air |  |
| 5 | 29.3615 | 4.4049 | 1.57 / 71.3 | element 3 |
| 6 | -10.1707 | 0.0999 | air |  |
| 7 | 12.8038 | 3.6378 | 1.91 / 35.25 | element 4 |
| 8 | 38.0283 | 5.1905 | air |  |
| 9 | infinity | -0.4633 | air | stop |
| 10 | 11.6272 | 5.0515 | 1.7 / 51.12 | element 5 |
| 11 | -7.9302 | 1.5018 | 1.95 / 17.94 | element 6 |
| 12 | -75.3443 | 3.0251 | air |  |
| 13 | 101.912 | 2.8009 | 1.59 / 61.31 | element 7, asphere |
| 14 | 256.5227 | 0.86 | air | asphere |
| 15 | infinity | 0.5 | 1.52 / 64.2 |  |
| 16 | infinity | 1.6 | air |  |
| 17 | infinity | 0.5 | 1.52 / 64.2 |  |
| 18 | infinity | 0.1253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 13 | 199.9985 | -2.1288E-03 | 1.4711E-05 | -4.2413E-06 | -4.4005E-08 | 7.2442E-08 | -5.9477E-09 | -8.8104E-11 |
| 14 | 200.007 | -1.8317E-03 | -6.1645E-05 | 1.4615E-05 | -1.7407E-06 | 1.0371E-07 | -1.5833E-09 | -1.521E-10 |

| surface | A18 | A20 |
|---|---|---|
| 13 | 2.36792E-11 | -6.28831E-13 |
| 14 | 8.20394E-12 | -1.21591E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9832 | mm | 0.032 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 4.62 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
