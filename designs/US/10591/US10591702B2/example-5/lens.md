# Camera lens, 11 elements, 45.426 mm, f/2.88

- lens: US10591702B2/example-5
- source: US10591702B2
- example: Example 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.426
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 45.426 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 416.72013 | 1.8 | 1.59551 / 39.24 | element 1 |
| 2 | 24.39567 | 6.032 | air |  |
| 3 | 86.32238 | 1.6 | 1.497 / 81.54 | element 2 |
| 4 | 28.86838 | 0.819 | air |  |
| 5 | 28.79568 | 5.925 | 1.8515 / 40.78 | element 3 |
| 6 | 84.70214 | 8.003 | air |  |
| 7 | 27.04352 | 8.376 | 1.6516 / 58.55 | element 4 |
| 8 | -172.3596 | 3.123 | air |  |
| 9 | -741.0314 | 7.5 | 1.497 / 81.54 | element 5 |
| 10 | -14.73849 | 1.01 | 1.51742 / 52.43 | element 6 |
| 11 | -253.76738 | 4.151 | air |  |
| 12 | infinity | 8.294 | air | stop |
| 13 | -14.59602 | 1.1 | 1.69895 / 30.05 | element 7 |
| 14 | 108.99296 | 5.408 | 1.497 / 81.54 | element 8 |
| 15 | -29.20712 | 0.15 | air |  |
| 16 | 134.31087 | 8.157 | 1.8208 / 42.71 | element 9, asphere |
| 17 | -27.65827 | 1.993 | air | asphere |
| 18 | -49.74308 | 4.552 | 1.9165 / 31.6 | element 10 |
| 19 | -29.39529 | 1.047 | air |  |
| 20 | -26.39569 | 1.5 | 1.58144 / 40.75 | element 11 |
| 21 | -365.85902 | 25 | air |  |
| 22 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | -1 | -1.9188974E-06 | -2.0138915E-07 | 2.3397334E-08 | 6.6841292E-10 | -1.0064739E-10 | -5.2934958E-13 | 1.8523759E-13 |
| 17 | -1 | 9.1742045E-06 | -7.5344617E-07 | 8.2589798E-08 | -2.4229216E-09 | -1.4929255E-10 | 1.4997132E-11 | -2.5550288E-13 |

| surface | A11 | A12 |
|---|---|---|
| 16 | -1.0287849E-16 | -1.1396272E-16 |
| 17 | -1.4624103E-14 | 5.0254606E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.426 | mm | 0.182 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
