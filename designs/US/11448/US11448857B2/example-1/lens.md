# Wide-angle lens, 7 elements, 2.24 mm, f/2.32

- lens: US11448857B2/example-1
- source: US11448857B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.32
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 4 aspheric surfaces. The focal length is 2.24 mm at f/2.32, with a half field
of 97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 3.3 | 2.1356 | air |  |
| 3 | 28.8197 | 0.5 | 1.5891 / 61.2 | element 2 |
| 4 | 2.3418 | 1.5235 | air |  |
| 5 | -16.5 | 1.8 | 1.5311 / 55.7 | element 3, asphere |
| 6 | -9.5605 | 0.1 | air | asphere |
| 7 | 8.4557 | 2.2 | 1.5174 / 52.1 | element 4 |
| 8 | -3.8111 | 0 | air |  |
| 9 | infinity | 1.8487 | air | stop |
| 10 | 5.0173 | 2.6 | 1.5891 / 61.2 | element 5 |
| 11 | -3 | 0.48 | 1.8051 / 25.4 | element 6 |
| 12 | 5.3655 | 0.2453 | air |  |
| 13 | 4.371 | 3.0212 | 1.5311 / 55.7 | element 7, asphere |
| 14 | -5.3017 | 1.2788 | air | asphere |
| 15 | infinity | 0.8 | 1.5167 / 64.1 |  |
| 16 | infinity | 0.7625 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.01028 | -4.75E-03 | 1.66E-04 | -9.8E-05 | 1.12E-05 |
| 6 | -0.18758 | -7.3E-04 | 5.48E-04 | -1.1E-04 | 2.4E-05 |
| 13 | -0.788 | -5.39E-03 | 3.05E-04 | -1.3E-05 | 2.65E-07 |
| 14 | -5.95155 | -4.04E-03 | 1.9E-04 | -9.1E-06 | 6.75E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
