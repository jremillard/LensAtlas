# Wide-angle lens, 6 elements, 2.26 mm, f/2.27

- lens: US12838417B2/table-7
- source: US12838417B2
- example: Table 7, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.27
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Young Optics Inc. from the patent "Low thermal-drift optical lens". It has 6
elements and 4 aspheric surfaces. The focal length is 2.26 mm at f/2.27, with a half field of 91
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.783 | 1.683 | 1.911 / 35.037 | element 1 |
| 2 | 1.445 | 1.057 | air |  |
| 3 | -22.342 | 0.403 | 1.667 / 20.36 | element 2, asphere |
| 4 | -9.961 | 0.25 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | -9.186 | 1.728 | 1.749 / 35.283 | element 3 |
| 7 | -2.126 | 0.1 | air |  |
| 8 | 5.873 | 2.216 | 1.55 / 75.496 | element 4 |
| 9 | -3.056 | 0.5 | 1.986 / 16.484 | element 5 |
| 10 | 24.323 | 0.1 | air |  |
| 11 | 5.604 | 2.049 | 1.513 / 57.08 | element 6, asphere |
| 12 | -4.262 | 0.148 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 1.852 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.167 |  |
| 16 | infinity | 0.055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.29E-03 | 4.81E-02 | -1.03E-01 | 1.39E-01 | -9.09E-02 | 2.27E-02 |
| 4 | 0 | 3.42E-02 | 9.62E-02 | -2.51E-01 | 3.96E-01 | -2.97E-01 | 9.02E-02 |
| 11 | 0 | -6.46E-03 | 2.96E-03 | -1.12E-03 | 2.45E-04 | -2.76E-05 | 1.15E-06 |
| 12 | 0 | 3.52E-03 | 2.36E-03 | -6.86E-04 | 1.13E-04 | -9.59E-06 | 2.79E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
