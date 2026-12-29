# Zoom lens, 7 elements, 8.1 to 15.6 mm, f/3.62 to 5.84

- lens: US5963377A/example-5
- source: US5963377A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.6
- f_number: 3.62 to 5.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
7 elements and 5 aspheric surfaces. The focal length is 8.1 to 15.6 mm at f/3.62 to 5.84. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 3.62 | not given | 6.6 | 2.492 | 0.2 | 0.425395 |
| 2 | 11.3 | 4.68 | not given | 4.449 | 1.411 | 3.432 | 0.426369 |
| 3 | 15.6 | 5.84 | not given | 1.913 | 0.999 | 6.379 | 0.427602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -276.988 | 0.8 | 1.801 / 46.54 | element 1 |
| 2 | 8.261 | 1.1 | air |  |
| 3 | 8.148 | 2 | 1.834 / 37.05 | element 2 |
| 4 | 13.054 | d4 | air |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 2.702 | 1.9 | 1.48749 / 70.44 | element 3 |
| 7 | -11.331 | 0.16 | air |  |
| 8 | -5.21 | 0.797 | 1.84666 / 23.82 | element 4, asphere |
| 9 | -10.54 | 0.398 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -6.671 | 0.64 | 1.5834 / 30.23 | element 5, asphere |
| 12 | -6.805 | 1.5 | air | asphere |
| 13 | -2.938 | 0.3 | 1.51823 / 58.96 | element 6 |
| 14 | -7.065 | d14 | air |  |
| 15 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 2 | 1.6405 / 60.08 | element 7 |
| 18 | -7.143 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 4.4482E-03 | 0 | 1.4294E-03 | 0 | -1.0774E-04 | 0 |
| 9 | 0 | 0 | 9.3351E-03 | 0 | 1.7133E-03 | 0 | 1.7999E-04 | 0 |
| 11 | 0 | 7.026E-04 | 1.1883E-03 | 1.5588E-03 | 4.4261E-05 | -7.8636E-05 | 1.403E-04 | -6.6205E-05 |
| 12 | 0 | 0 | 2.5075E-03 | 2.2412E-04 | 1.4899E-04 | 6.838E-06 | 2.4088E-05 | -4.0559E-05 |
| 18 | 0 | 0 | 1.9302E-06 | 0 | -1.6768E-08 | 0 | -9.6374E-11 | 0 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 8 | -1.3632E-05 | 0 | 0 |
| 9 | 1.0903E-05 | 0 | 0 |
| 11 | 1.1538E-05 | 1.0503E-07 | 1.2478E-06 |
| 12 | 2.1298E-05 | -5.0301E-06 | 1.5328E-10 |
| 18 | -3.2959E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.6 | mm | 0.0624 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
