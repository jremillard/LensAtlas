# Miniature camera lens, 6 elements, 4.23 mm, f/2.2

- lens: US10345558B2/embodiment-1
- source: US10345558B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.2
- half_field_deg: 34.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.23 mm at f/2.2, with a
half field of 34.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.319 | air | stop |
| 2 | 1.609 | 0.577 | 1.535 / 55.7 | element 1, asphere |
| 3 | -23.114 | 0.055 | air | asphere |
| 4 | 2.92 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.354 | 0.302 | air | asphere |
| 6 | 20.573 | 0.341 | 1.535 / 55.7 | element 3, asphere |
| 7 | -4.652 | 0.294 | air | asphere |
| 8 | -2.455 | 0.25 | 1.535 / 55.7 | element 4, asphere |
| 9 | -6.911 | 0.141 | air | asphere |
| 10 | -1.311 | 0.27 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.361 | 0.03 | air | asphere |
| 12 | 2.355 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.589 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.020993 | 4.53E-03 | 1.9758E-02 | -3.9933E-02 | -1.0934E-02 | 9.0967E-02 | -6.6853E-02 | 0 |
| 3 | 0 | -3.0765E-02 | 1.4259E-01 | -1.611E-01 | 2.6561E-02 | 5.4173E-02 | -4.3766E-02 | 0 |
| 4 | -38.993 | -6.1571E-02 | 7.9731E-02 | 4.6862E-02 | -1.6832E-01 | 5.7237E-02 | 1.8332E-02 | 0 |
| 5 | -5.4696 | 9.9413E-03 | 2.1949E-02 | 1.5909E-01 | -2.9736E-01 | 1.8063E-01 | -1.7565E-02 | 0 |
| 6 | 0 | -9.1727E-03 | -4.8493E-02 | 3.3321E-03 | 6.9332E-02 | 6.5978E-03 | -6.1173E-03 | 0 |
| 7 | -55.276 | -3.0678E-02 | -6.3997E-02 | 2.785E-02 | 1.2766E-02 | 3.2965E-02 | 1.3085E-02 | 0 |
| 8 | 0 | -5.2358E-02 | -1.0926E-01 | 7.4593E-02 | -3.3805E-02 | 3.5276E-02 | 6.3378E-02 | -5.4731E-02 |
| 9 | 17.864 | -1.5021E-01 | -2.4979E-03 | 3.0604E-02 | 3.1164E-02 | -1.2319E-02 | -1.5182E-03 | -9.6178E-05 |
| 10 | -6.3356 | -4.2216E-02 | -2.3669E-02 | 1.0041E-01 | -4.8129E-02 | -1.5718E-04 | 5.2758E-03 | -1.645E-03 |
| 11 | -0.68591 | 1.1267E-01 | -3.7552E-02 | 2.9116E-02 | 8.9581E-03 | -4.7844E-03 | -3.7455E-03 | 1.2883E-03 |
| 12 | -5.1389 | -1.6973E-01 | 9.2199E-02 | -6.5655E-02 | 3.8567E-02 | -1.222E-02 | 1.9055E-03 | -1.1639E-04 |
| 13 | -4.585 | -8.4558E-02 | 3.0662E-02 | -1.3645E-02 | 4.4273E-03 | -9.1078E-04 | 1.0201E-04 | -4.5544E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2304 | mm | 0.0169 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
