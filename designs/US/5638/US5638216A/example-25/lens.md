# Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.8

- lens: US5638216A/example-25
- source: US5638216A
- example: Example 25, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.4
- f_number: 1.8 to 2.8
- half_field_deg: 30.65 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 11.4 mm at f/1.8 to 2.8, with a half field of 30.65 to 3 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 30.65 | 0.16 | 3.68 | 1.35 | 0.81121 |
| 2 | 3.5 | not given | not given | 2.32 | 1.53 | 0.45 | 1.709815 |
| 3 | 11.4 | 2.8 | 3 | 3.58 | 0.26 | 1.35 | 0.821621 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3289 | 0.2222 | 1.84666 / 23.8 | element 1 |
| 2 | 4.2564 | 0.9444 | 1.60311 / 60.7 | element 2 |
| 3 | -1257.6119 | 0.037 | air |  |
| 4 | 3.7131 | 0.5556 | 1.6968 / 55.5 | element 3 |
| 5 | 8.8384 | d5 | air |  |
| 6 | 6.2649 | 0.0926 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9921 | 0.5706 | air |  |
| 8 | -2.0295 | 0.0926 | 1.6968 / 55.5 | element 5 |
| 9 | 4.9998 | 0.2037 | air |  |
| 10 | 3.1169 | 0.2963 | 1.84666 / 23.8 | element 6 |
| 11 | 36.3877 | d11 | air |  |
| 12 | infinity | 0.2037 | air | stop |
| 13 | 2.7176 | 0.5556 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -9.56 | d14 | air |  |
| 15 | 2.9672 | 0.0926 | 1.84666 / 23.8 | element 8 |
| 16 | 1.4196 | 0.0707 | air |  |
| 17 | 1.6523 | 0.7222 | 1.58313 / 59.4 | element 9 |
| 18 | -3.5114 | 1.2037 | air | asphere |
| 19 | infinity | 0.9815 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.2539 | -2.6949E-02 | -3.4612E-03 | -5.2691E-03 | 1.0941E-03 |
| 18 | 2.5205 | 2.615E-03 | -2.0156E-03 | -1.2918E-02 | 3.1896E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 25 in text.md |
| f_2 | focal length | position 2 | 3.5 | mm | 0.051 | printed | lens table of Example 25 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.051 | printed | lens table of Example 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
