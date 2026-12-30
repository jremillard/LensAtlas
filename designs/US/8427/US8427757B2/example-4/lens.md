# Camera lens, 13 elements, 5.11 mm, f/3.87

- lens: US8427757B2/example-4
- source: US8427757B2
- example: Example 4, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 3.87
- half_field_deg: 40.81
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 8 aspheric surfaces. The focal length is 5.11 mm at f/3.87, with a half field of 40.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.815 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.203 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 14.353 | 2.45 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | -225.129 | 1.57 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -21.735 | 0.2 | air | asphere |
| 7 | 14.371 | 2.83 | 1.497 / 81.54 | element 3, asphere |
| 8 | -43.962 | 1 | air |  |
| 9 | -8.095 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.41 | 0.5 | air | asphere |
| 11 | 14.021 | 2.18 | 1.94595 / 17.98 | element 5 |
| 12 | -7.657 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 14.8 | 15 | air |  |
| 14 | 10.105 | 1.58 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -62.641 | 0.2 | air | asphere |
| 16 | infinity | 6.95 | air | stop |
| 17 | 14.907 | 3 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.525 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -8.743 | 4.21 | air |  |
| 20 | -90.671 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.354 | 2.71 | 1.51633 / 64.14 | element 11 |
| 22 | 57.22 | 5.6 | air |  |
| 23 | 26.403 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 13.733 | 2.39 | 2.00178 / 19.32 | element 13 |
| 25 | -21.497 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 5.90087E-06 | 7.00893E-08 | 1.31987E-09 | -7.21474E-12 |
| 6 | 0 | -5.54274E-06 | -4.23044E-08 | 1.28571E-09 | -1.27928E-24 |
| 7 | 0 | -2.64453E-05 | -1.90221E-07 | 2.12647E-11 | 7.84124E-26 |
| 9 | -0.074 | 7.53985E-04 | 1.5873E-05 | -6.16945E-07 | -9.09258E-26 |
| 10 | 0 | -2.14093E-04 | 2.30259E-05 | -2.9197E-07 | -3.6835E-25 |
| 14 | 2.066 | -3.91199E-04 | -9.37348E-06 | 1.38175E-07 | 1.93639E-26 |
| 15 | 2.468 | 4.07172E-05 | -5.91157E-06 | 4.0398E-07 | 2.56493E-26 |
| 17 | -2.32 | -1.67478E-04 | 4.49663E-08 | 3.31893E-07 | -5.84793E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 13, 16, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
