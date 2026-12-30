# Zoom projection lens, 10 elements, 1 mm

- lens: US7542213B2/table-1
- source: US7542213B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projecting zoom lens and projection
display device". It has 10 elements and 4 aspheric surfaces. The focal length is 1 mm, with a half
field of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.999 | 0.0624 | 1.62041 / 60.3 | element 1 |
| 2 | 0.9043 | 0.2863 | air |  |
| 3 | 19.6555 | 0.114 | 1.51007 / 56.2 | element 2, asphere |
| 4 | 2.8618 | 0.5925 | air | asphere |
| 5 | 44.2508 | 0.102 | 1.834 / 37.2 | element 3 |
| 6 | -5.3355 | 0.0163 | air |  |
| 7 | 2.2209 | 0.1617 | 1.834 / 37.2 | element 4 |
| 8 | -13.5546 | 0.1085 | air |  |
| 9 | infinity | 0.8172 | air | stop |
| 10 | 1.5654 | 0.1709 | 1.48749 / 70.2 | element 5 |
| 11 | -3.4049 | 0.0163 | air |  |
| 12 | infinity | 0.0651 | 1.68458 / 31.1 | element 6, asphere |
| 13 | 1.8261 | 0.2465 | air | asphere |
| 14 | -0.7168 | 0.0461 | 1.84666 / 23.8 | element 7 |
| 15 | 2.853 | 0.3875 | 1.497 / 81.6 | element 8 |
| 16 | -0.9324 | 0.0109 | air |  |
| 17 | 56.303 | 0.3142 | 1.801 / 35 | element 9 |
| 18 | -1.4913 | 0.0163 | air |  |
| 19 | 4.0896 | 0.197 | 1.79952 / 42.2 | element 10 |
| 20 | -7.4908 | 0.5372 | air |  |
| 21 | infinity | 1.4109 | 1.51633 / 64.1 |  |
| 22 | infinity | -0.000105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.6616E-02 | 3.2669E-01 | -6.7798E-01 | 8.3947E-01 | 4.3344E-01 | -1.4825E+00 | -1.4743E+00 | 2.2586E+00 |
| 4 | 0 | 1.4255E-01 | -3.3629E-01 | 8.4327E-01 | -6.5992E-01 | -4.4818E-01 | -1.2257E-03 | -5.9949E-01 | 9.7137E-01 |
| 12 | 0 | 0 | 1.6971E+00 | 0 | -1.0461E+01 | 0 | 4.7201E+01 | 0 | -1.2447E+02 |
| 13 | 0 | 0 | 1.8856E+00 | 0 | -1.0669E+01 | 0 | 5.0897E+01 | 0 | -1.5069E+02 |

| surface | A12 |
|---|---|
| 3 | 0 |
| 4 | 0 |
| 12 | 1.4257E+02 |
| 13 | 2.0234E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
