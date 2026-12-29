# Zoom lens, 6 elements, 5.05 to 15.03 mm, f/2.85 to 5.45

- lens: US6191896B1/example-8
- source: US6191896B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 15.03
- f_number: 2.85 to 5.45
- half_field_deg: 32.35 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 5.05 to 15.03 mm at f/2.85 to
5.45, with a half field of 32.35 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.85 | 32.35 | 13.5 | 4.11 | 4.28 | 1.001132 |
| 2 | 9.5 | not given | not given | 4.16 | 2.88 | 10.24 | 1.002718 |
| 3 | 15.03 | 5.45 | 12 | 0.8 | 2.11 | 16.97 | 1.002788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.405 | 1.3 | 1.72874 / 49.2 | element 1, asphere |
| 2 | 5.5 | 1.08 | air |  |
| 3 | 7.258 | 1.8 | 1.847 / 23.8 | element 2 |
| 4 | 13 | d4 | air |  |
| 5 | 6.388 | 2.2 | 1.697 / 55.5 | element 3 |
| 6 | -16.855 | 1.95 | air |  |
| 7 | -5.458 | 1 | 1.846659 / 23.8 | element 4 |
| 8 | -57.388 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.34 | 1.5 | 1.583126 / 59.4 | element 5 |
| 11 | -15.429 | d11 | air | asphere |
| 12 | 13.732 | 1.5 | 1.487 / 70.4 | element 6 |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 3 | 1.51633 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0.000367661 | -0.00000162836 | 0.0000000429338 | -0.000000000349687 |
| 11 | 0 | 5.78942E-04 | 6.97475E-05 | -1.16748E-05 | 7.07112E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 15.03 | mm | 0.0601 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
