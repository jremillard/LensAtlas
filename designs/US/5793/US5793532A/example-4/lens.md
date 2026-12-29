# Zoom lens, 6 elements, 20.3 to 58.8 mm, f/4.65 to 8.07

- lens: US5793532A/example-4
- source: US5793532A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 58.8
- f_number: 4.65 to 8.07
- half_field_deg: 39.9 to 16.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 2
aspheric surfaces. The focal length is 20.3 to 58.8 mm at f/4.65 to 8.07, with a half field of 39.9
to 16.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 4.65 | 39.9 | 12.1285 | 0.22 | 10.032 | 4.992573 |
| 2 | 34.6 | 6 | 26.15 | 4.5364 | 1.835 | 8.7973 | 15.290918 |
| 3 | 58.8 | 8.07 | 16.45 | 3.6148 | 2.4723 | 2 | 45.76862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.7769 | 1.32 | 1.6968 / 55.53 | element 1 |
| 2 | 12.1301 | d2 | air |  |
| 3 | 12.1199 | 4.3 | 1.60342 / 38.01 | element 2 |
| 4 | 322.7801 | 3.171 | air |  |
| 5 | -28.573 | 1.25 | 1.80518 / 25.43 | element 3, asphere |
| 6 | 32.9013 | d6 | air |  |
| 7 | 20.4613 | 3.5 | 1.51823 / 58.96 | element 4 |
| 8 | -10.4804 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -17.887 | 2.5 | 1.60562 / 43.72 | element 5 |
| 11 | -14.3983 | 5.509 | air |  |
| 12 | -11.1043 | 1.8 | 1.6968 / 55.53 | element 6 |
| 13 | -46.4332 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.8345E-04 | -8.3193E-07 | -9.7622E-09 | 3.8491E-10 |
| 8 | 0 | 4.3642E-05 | 1.3774E-06 | -2.1866E-08 | 6.1321E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 34.6 | mm | 0.138 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
