# Zoom lens, 6 elements, 5.5 to 9.17 mm, f/2.9 to 4

- lens: US7113347B2/example-6
- source: US7113347B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.5 to 9.17
- f_number: 2.9 to 4
- half_field_deg: 30.7 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 4 aspheric surfaces. The focal length is 5.5 to 9.17 mm at f/2.9 to 4,
with a half field of 30.7 to 17.2 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.9 | 30.7 | 7.52 | 4.91 | 3.41 | 0.997792 |
| 2 | 7.79 | not given | not given | 4.27 | 9.63 | 1.68 | 0.999998 |
| 3 | 10.6 | 4 | 17.2 | 1.72 | 13.06 | 1.23 | 1.008562 |
| 4 | 6.53 | not given | not given | 5.89 | 7.43 | 2.38 | 1.002732 |
| 5 | 9.17 | not given | not given | 2.88 | 11.5 | 1.3 | 0.998935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.453 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 3.694 | 0.9 | air | asphere |
| 3 | 5.082 | 2.1 | 1.80518 / 25.4 | element 2 |
| 4 | 8.267 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 13.292 | 1.6 | 1.73077 / 40.5 | element 3, asphere |
| 7 | -12.248 | 0.95 | air |  |
| 8 | -4.673 | 0.6 | 1.76182 / 26.5 | element 4 |
| 9 | 23.052 | 2 | 1.7725 / 49.6 | element 5 |
| 10 | -5.042 | d10 | air | asphere |
| 11 | 19.454 | 1.6 | 1.60311 / 60.6 | element 6, asphere |
| 12 | -1267.56 | d12 | air |  |
| 13 | infinity | 2.8 | 1.51633 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.973942 | 1.43792E-03 | 2.73074E-05 | 1.56359E-06 |
| 6 | 12.7994 | -7.8539E-04 | -6.33445E-05 | -9.01039E-07 |
| 10 | 0.847026 | 1.28637E-03 | 2.36015E-05 | 7.5479E-06 |
| 11 | 0 | -4.37109E-04 | 1.62332E-05 | -1.26788E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.79 | mm | 0.0312 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 10.6 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 6.53 | mm | 0.0261 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 9.17 | mm | 0.0367 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
