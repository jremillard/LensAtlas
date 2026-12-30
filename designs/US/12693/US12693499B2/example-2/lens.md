# Camera lens, 8 elements, 3.847 mm

- lens: US12693499B2/example-2
- source: US12693499B2
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.847
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by MAXELL, LTD. from the patent "Imaging lens system, camera module, in-vehicle
system, vehicle". It has 8 elements and 3 aspheric surfaces. The focal length is 3.847 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.392 | 1.122 | 1.768 / 49.2 | element 1, asphere |
| 2 | 3.993 | 5.262 | air | asphere |
| 3 | -8.71 | 3.273 | 1.55 / 75.5 | element 2 |
| 4 | -17.131 | 0.25 | air |  |
| 5 | 17.734 | 1.895 | 1.911 / 35.3 | element 3 |
| 6 | -41.865 | 1.15 | air |  |
| 7 | infinity | 1.503 | air | stop |
| 8 | 11.912 | 1.712 | 1.569 / 56 | element 4 |
| 9 | -22.557 | 0.069 | air |  |
| 10 | 9.925 | 2.505 | 1.593 / 68.6 | element 5 |
| 11 | -10.028 | 0.005 | 1.517 / 43 | element 6 |
| 12 | -10.028 | 0.54 | 1.87 / 20 | element 7 |
| 13 | 23.038 | 2.318 | air |  |
| 14 | 10.183 | 2.87 | 1.619 / 63.9 | element 8, asphere |
| 15 | 57.541 | 0.798 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.026 | 1.93868E-04 | -1.20096E-05 | 2.82312E-07 | -3.50854E-09 | 1.78853E-11 |
| 2 | -0.843 | 1.7151E-03 | 4.473E-05 | 3.86236E-07 | -7.34345E-09 | 5.87715E-09 |
| 14 | -0.821 | -1.49667E-03 | 2.39402E-05 | -4.58026E-06 | 2.19582E-07 | -2.57041E-09 |
| 15 | 0 | -5.35677E-04 | -7.88816E-06 | 1.7152E-07 | 1.98839E-08 | 8.46998E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.847 | mm | 0.0154 | printed | text of the example, in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
