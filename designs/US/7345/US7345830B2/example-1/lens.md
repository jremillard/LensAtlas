# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-1
- source: US7345830B2
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.3559 | 0.20958 | 1.46825 / 78 | element 1, asphere |
| 3 | 6.2432 | 0.1654 | air | asphere |
| 4 | -0.3413 | 0.13055 | 1.602929 / 28 | element 2, asphere |
| 5 | -0.8857 | 0.01741 | air | asphere |
| 6 | 0.5895 | 0.15644 | 1.508692 / 56 | element 3, asphere |
| 7 | 0.6129 | 0.04784 | air | asphere |
| 8 | 0.2826 | 0.1485 | 1.508692 / 56 | element 4, asphere |
| 9 | 0.304 | 0.12184 | air | asphere |
| 10 | infinity | 0.06962 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.12094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2767 | -0.04976 | 1.023 | -10.37 | 10.18 | 122 | 197 | -1500 | -17000 |
| 3 | 0 | -0.1716 | -1.29 | -12.59 | -30.78 | 235.6 | 110.2 | -17660 | 24990 |
| 4 | 0.64 | -1.312 | 0.009231 | 39.28 | -145.5 | -868.4 | 2401 | 36110 | -175000 |
| 5 | -3.632 | -2.346 | -18.44 | 109 | 28.04 | -686.1 | -855.2 | 5757 | 2847 |
| 6 | -1.2533 | -2.029 | 6.589 | 2.914 | -28.31 | -202.4 | 209 | 2525 | -5427 |
| 7 | -0.4072 | -0.3573 | -6.054 | -0.1781 | 20.27 | -56.87 | 40.09 | 178.4 | -473.4 |
| 8 | -7.293 | 1.211 | -5.793 | -15.8 | 5.763 | 49.83 | 18.94 | -36.9 | -17.82 |
| 9 | -4.869 | 0.4703 | -7.319 | 10.38 | -17.46 | -13.39 | 70.94 | 98.25 | -229.3 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.5 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The K of the patent is 1 + K of this file: K = 1 means a sphere there, and rays come together only
  this way.
- A10 of surface 7 is printed as -4.734 x 10^3. With it the rays at 27 degrees scatter over 0.09 mm
  (focal length 1 mm), with -4.734 x 10^2 over about 0.01 mm. Example 3 has -4.452 x 10^2 there. The
  smaller value is entered. A9 of surface 8 is printed "-3.690 x", its last digits are lost; it is
  taken as -3.690 x 10.
