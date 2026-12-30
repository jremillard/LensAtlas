# Camera lens, 15 elements, 6.4 mm, f/2.06

- lens: US10545335B2/lens-table-1
- source: US10545335B2
- example: Lens table 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.4
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and image pickup apparatus
and image pickup system including the same". It has 15 elements and 6 aspheric surfaces. The focal
length is 6.4 mm at f/2.06.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.733 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 42.441 | 4.82 | 1.7725 / 49.6 | element 2 |
| 3 | -176.784 | 0.15 | air |  |
| 4 | 31.03 | 2.73 | 1.804 / 46.6 | element 3 |
| 5 | 62.13 | 0.6 | air |  |
| 6 | 53.03 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 10.663 | 3.04 | air |  |
| 8 | -39.841 | 0.8 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 131.643 | 1.99 | air | asphere |
| 10 | -12.769 | 0.5 | 1.6968 / 55.5 | element 6 |
| 11 | 58.578 | 0.49 | air |  |
| 12 | 44.559 | 1.55 | 1.95906 / 17.5 | element 7 |
| 13 | -47.716 | 17.47 | air |  |
| 14 | infinity | 17.63 | air | stop |
| 15 | 14.492 | 2.23 | 1.88202 / 37.2 | element 8, asphere |
| 16 | 35.17 | 0.17 | air | asphere |
| 17 | 17.497 | 2.32 | 1.48749 / 70.2 | element 9 |
| 18 | 176.882 | 0.31 | air |  |
| 19 | 14.78 | 1.66 | 1.497 / 81.5 | element 10 |
| 20 | 30.162 | 0.5 | 2.00069 / 25.5 | element 11 |
| 21 | 9.317 | 0.5 | air |  |
| 22 | 10.296 | 3.87 | 1.497 / 81.5 | element 12, asphere |
| 23 | -24.797 | 2 | air | asphere |
| 24 | 69.016 | 0.45 | 1.883 / 40.8 | element 13 |
| 25 | 9.819 | 1.05 | 1.89286 / 20.4 | element 14 |
| 26 | 12.189 | 10.47 | air |  |
| 27 | 12.093 | 4.28 | 1.497 / 81.5 | element 15 |
| 28 | -67.237 | 2.48 | air |  |
| 29 | infinity | 1.72 | 1.515 / 70 |  |
| 30 | infinity | 2.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | -4.47637 | 0 | 1.46851E-05 | 0 | 7.39012E-08 | 0 | -4.58297E-09 | 0 |
| 9 | -1.97936 | 5.13211E-05 | 0 | 5.02218E-06 | 0 | -6.95625E-08 | 0 | 0 |
| 15 | -0.0255124 | 3.4992E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | -1.93738 | 4.32679E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0.818784 | -1.39872E-04 | 0 | -4.46451E-07 | 0 | -3.37644E-08 | 0 | 0 |
| 23 | -34.8068 | -1.83963E-04 | 0 | 8.18669E-06 | 0 | -1.80381E-07 | 0 | 2.33486E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.69 | mm | 0.0228 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13, 14, 23, 26 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
