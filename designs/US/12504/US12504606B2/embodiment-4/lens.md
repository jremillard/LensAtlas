# Camera lens, 5 elements, 30.9 mm, f/5.7

- lens: US12504606B2/embodiment-4
- source: US12504606B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 5.7
- half_field_deg: 15
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and electronic
apparatus including the same". It has 5 elements and 4 aspheric surfaces. The focal length is 30.9
mm at f/5.7, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.002 | 2.3 | 1.59201 / 67.02 | element 1, asphere |
| 2 | -11.229 | 0.05 | air | asphere |
| 3 | -13.451 | 0.7 | 1.6727 / 32.17 | element 2 |
| 4 | 15.222 | 1.566 | air |  |
| 5 | 18.014 | 2.115 | 1.65037 / 21.52 | element 3, asphere |
| 6 | -8.016 | 0.05 | air |  |
| 7 | -12.483 | 0.38 | 1.63492 / 23.89 | element 4, asphere |
| 8 | 14.092 | 0.195 | air |  |
| 9 | 70.782 | 0.8 | 1.5441 / 56.09 | element 5 |
| 10 | 7.459 | 15.892 | air |  |
| 11 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 12 | infinity | 1.805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.29731 | 2.195342E-04 | 8.913553E-06 | 5.892245E-07 | -3.839576E-08 | 2.956529E-09 | -1.237125E-10 |
| 2 | 0 | 5.759507E-04 | 5.075955E-06 | -9.299936E-07 | 2.318091E-08 | -9.631075E-10 | 0 |
| 5 | 1.1247 | -3.492504E-04 | 1.598443E-05 | -1.128265E-05 | 8.132423E-07 | -3.47828E-08 | 0 |
| 7 | -4.91678 | -7.364736E-04 | -2.555133E-05 | 1.123202E-05 | -4.399559E-07 | -6.896701E-08 | 7.195172E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
