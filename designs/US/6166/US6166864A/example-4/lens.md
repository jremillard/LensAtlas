# Zoom lens, 11 elements, 1 to 20.09 mm, f/1.45 to 3.8

- lens: US6166864A/example-4
- source: US6166864A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.09
- f_number: 1.45 to 3.8
- half_field_deg: 28.75 to 1.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to 20.09 mm at f/1.45 to
3.8, with a half field of 28.75 to 1.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 28.75 | 0.13 | 5.68 | 2.75 | 1.22 | 0.820822 |
| 2 | 6.64 | not given | not given | 4.33 | 1.48 | 1.46 | 2.51 | 0.8298898 |
| 3 | 20.09 | 3.8 | 1.55 | 5.52 | 0.29 | 3.58 | 0.39 | 0.8129649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.602 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 5.983 | 1.13 | 1.603112 / 60.6 | element 2 |
| 3 | -65.031 | 0.05 | air |  |
| 4 | 5.35 | 0.63 | 1.696797 / 55.5 | element 3 |
| 5 | 13.654 | d5 | air |  |
| 6 | 9.563 | 0.2 | 1.834807 / 42.7 | element 4 |
| 7 | 1.419 | 0.57 | air |  |
| 8 | -7.401 | 0.17 | 1.834 / 37.2 | element 5 |
| 9 | 3.555 | 0.12 | air |  |
| 10 | 2.506 | 0.66 | 1.84666 / 23.8 | element 6, asphere |
| 11 | -4.17 | 0.05 | air |  |
| 12 | -3.062 | 0.17 | 1.882997 / 40.8 | element 7 |
| 13 | 12.531 | d13 | air |  |
| 14 | infinity | 0.24 | air | stop |
| 15 | 4.296 | 0.83 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -4.552 | 0.17 | 1.84666 / 23.8 | element 9 |
| 17 | -6.489 | d17 | air |  |
| 18 | 3.016 | 0.17 | 1.805181 / 25.4 | element 10 |
| 19 | 1.615 | 0.83 | 1.583126 / 59.4 | element 11 |
| 20 | -7.51 | d20 | air | asphere |
| 21 | infinity | 0.8 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0.0226914 | -3.8562E-04 | 1.31875E-04 | 5.87667E-05 | -7.29183E-04 | 0 |
| 15 | -0.890748 | -3.94769E-03 | 4.25368E-04 | -1.77499E-04 | 3.13494E-05 | 0 |
| 20 | -12.2783 | -2.03783E-03 | 2.76322E-03 | -3.99845E-03 | 3.24721E-03 | -1.41807E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 20.09 | mm | 0.0804 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
