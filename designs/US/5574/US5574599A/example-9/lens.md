# Zoom lens, 11 elements, 21.3 to 29.5 mm, f/3.6 to 4.6

- lens: US5574599A/example-9
- source: US5574599A
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.3 to 29.5
- f_number: 3.6 to 4.6
- half_field_deg: 45.6 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 11
elements and one aspheric surface. The focal length is 21.3 to 29.5 mm at f/3.6 to 4.6, with a half
field of 45.6 to 36.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 21.3 | 3.6 | 45.6 | 7.56 | 11.31 | 6.537853 |
| 2 | 25.55 | not given | not given | 4.54 | 10.01 | 10.540509 |
| 3 | 29.5 | 4.6 | 36.2 | 2.63 | 8.71 | 14.534561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.48 | 1.3 | 1.834 / 37.2 | element 1 |
| 2 | 14.49 | 4.45 | air |  |
| 3 | -1660.67 | 1.2 | 1.58313 / 59.4 | element 2 |
| 4 | 33.96 | 1.72 | air | asphere |
| 5 | 19.42 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 42.54 | d6 | air |  |
| 7 | 56.58 | 2.2 | 1.60738 / 56.8 | element 4 |
| 8 | -33.38 | 1.24 | air |  |
| 9 | infinity | 0.46 | air | stop |
| 10 | 17.88 | 4.6 | 1.6393 / 44.9 | element 5 |
| 11 | -13.01 | 2.1 | 1.8061 / 41 | element 6 |
| 12 | 53.04 | 0.25 | air |  |
| 13 | 26.08 | 3.3 | 1.6968 / 55.5 | element 7 |
| 14 | -22.28 | 1 | 1.80518 / 25.4 | element 8 |
| 15 | 16.65 | 1.15 | air |  |
| 16 | 215.06 | 2.1 | 1.6668 / 33 | element 9 |
| 17 | -16.91 | d17 | air |  |
| 18 | -41.97 | 2.2 | 1.69895 / 30.1 | element 10 |
| 19 | -24.59 | 3.59 | air |  |
| 20 | -13.08 | 1 | 1.713 / 53.8 | element 11 |
| 21 | -35.54 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.38E-06 | -1.83E-07 | 2.49E-09 | -9.68E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.3 | mm | 0.0852 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 25.55 | mm | 0.102 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
