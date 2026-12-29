# Zoom lens, 9 elements, 7.13 to 20.74 mm, f/2.06 to 2.7

- lens: US6633437B1/example-1
- source: US6633437B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.13 to 20.74
- f_number: 2.06 to 2.7
- half_field_deg: 32.55 to 12.35
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 9 elements and 2 aspheric surfaces. The focal length is 7.13 to 20.74 mm at f/2.06 to
2.7, with a half field of 32.55 to 12.35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.13 | 2.06 | 32.55 | 0.6 | 24.27 | 5.76 | 1.57 | 2.002865 |
| 2 | 8.15 | not given | not given | 2.14 | 19.98 | 5.93 | 2 | 1.996373 |
| 3 | 12.16 | not given | not given | 7.6 | 10.06 | 6.76 | 3.32 | 2.00989 |
| 4 | 19.9 | not given | not given | 14.65 | 1.7 | 9.38 | 4.96 | 2.004967 |
| 5 | 20.74 | 2.7 | 12.35 | 16.18 | 1.84 | 9.92 | 4.67 | 2.004185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.215 | 3.7 | 1.51633 / 64.1 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 43.552 | 1.1 | 1.7495 / 35.3 | element 2 |
| 4 | 11.329 | 4.47 | air |  |
| 5 | -93.546 | 1 | 1.6935 / 53.2 | element 3 |
| 6 | 13.702 | 1.61 | air |  |
| 7 | 15.92 | 2.7 | 1.84666 / 23.9 | element 4 |
| 8 | 61.68 | d8 | air |  |
| 9 | infinity | 0.9 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 9.378 | 3.5 | 1.883 / 40.8 | element 5 |
| 12 | 209.089 | 0.2 | air |  |
| 13 | 11.069 | 2.15 | 1.7433 / 49.3 | element 6, asphere |
| 14 | -21.135 | 0.5 | 1.84666 / 23.9 | element 7 |
| 15 | 5.994 | 1.2 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 16.383 | 2.1 | 1.8061 / 40.7 | element 8, asphere |
| 18 | -41.934 | 0.8 | 1.58144 / 40.8 | element 9 |
| 19 | infinity | d19 | air |  |
| 20 | infinity | 3.39 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.43134 | -2.4855E-04 | -8.0173E-06 | 2.4656E-07 | -8.5528E-09 |
| 17 | 1.3914 | -6.8845E-05 | 2.435E-07 | -1.3222E-08 | 1.6634E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.13 | mm | 0.0285 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.15 | mm | 0.0326 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.16 | mm | 0.0486 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 19.9 | mm | 0.0796 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 20.74 | mm | 0.083 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
