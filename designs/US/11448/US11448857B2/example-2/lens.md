# Wide-angle lens, 7 elements, 2.26 mm, f/2.39

- lens: US11448857B2/example-2
- source: US11448857B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.39
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 4 aspheric surfaces. The focal length is 2.26 mm at f/2.39, with a half field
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
| 2 | 3.3 | 2.0693 | air |  |
| 3 | 22.5039 | 0.5 | 1.5891 / 61.2 | element 2 |
| 4 | 2.234 | 1.4852 | air |  |
| 5 | -27.6196 | 1.8 | 1.5311 / 55.7 | element 3, asphere |
| 6 | -14.093 | 0.1 | air | asphere |
| 7 | 7.3398 | 2.2 | 1.5174 / 52.1 | element 4 |
| 8 | -3.815 | 0 | air |  |
| 9 | infinity | 1.7642 | air | stop |
| 10 | 5.0089 | 2.6 | 1.5891 / 61.2 | element 5 |
| 11 | -3 | 0.48 | 1.8051 / 25.4 | element 6 |
| 12 | 5.7104 | 0.1474 | air |  |
| 13 | 4.4845 | 2.739 | 1.5311 / 55.7 | element 7, asphere |
| 14 | -5.8624 | 1.4043 | air | asphere |
| 15 | infinity | 0.8 | 1.5167 / 64.1 |  |
| 16 | infinity | 0.8728 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 94.32793 | -2.77E-03 | 5.18E-04 | -2.1E-04 | 3.6E-05 |
| 6 | 6.676489 | 5.36E-04 | 3.43E-04 | -6.72E-05 | 1.84E-05 |
| 13 | -1.34768 | -6.15E-03 | 5.73E-04 | -9.07E-05 | 6E-06 |
| 14 | -14.2459 | -8.76E-03 | 9.07E-04 | -8.55E-05 | 2.68E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
