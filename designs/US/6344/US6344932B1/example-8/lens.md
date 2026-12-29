# Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.83

- lens: US6344932B1/example-8
- source: US6344932B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.74
- f_number: 1.65 to 2.83
- half_field_deg: 28.25 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 11.74 mm at f/1.65 to
2.83, with a half field of 28.25 to 2.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.25 | 0.12 | 2.91 | 1.58 | 1.19 | 0.517918 |
| 2 | 6.67 | not given | not given | 2.27 | 0.76 | 0.56 | 2.22 | 0.510066 |
| 3 | 11.74 | 2.83 | 2.6 | 2.68 | 0.35 | 1.52 | 1.25 | 0.516222 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.025 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 3.865 | 1.36 | 1.696797 / 55.5 | element 2 |
| 3 | -44.009 | 0.04 | air |  |
| 4 | 3.157 | 0.68 | 1.603112 / 60.6 | element 3 |
| 5 | 6.783 | d5 | air |  |
| 6 | 7.142 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.082 | 0.57 | air |  |
| 8 | -1.352 | 0.28 | 1.66532 / 55.4 | element 5 |
| 9 | 1.652 | 0.34 | 1.84666 / 23.8 | element 6 |
| 10 | 36.643 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 1.683 | 0.81 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -5.036 | 0.12 | 1.84666 / 23.8 | element 8 |
| 14 | -5.732 | 0.04 | air |  |
| 15 | 2.2 | 0.13 | 1.84666 / 20.4 | element 9 |
| 16 | 1.486 | d16 | air |  |
| 17 | 2.799 | 0.56 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -2.485 | 0.12 | 1.84666 / 23.8 | element 11 |
| 19 | -4.145 | d19 | air |  |
| 20 | infinity | 0.71 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -0.0886779 | -3.57128E-02 | 4.77429E-04 | -2.72979E-03 | -1.21393E-04 | 0 |
| 17 | -14.2386 | 6.71958E-02 | -4.7032E-02 | -6.15653E-03 | 4.84348E-02 | -2.77264E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 6.67 | mm | 0.0267 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11.74 | mm | 0.047 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
