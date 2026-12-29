# Zoom lens, 10 elements, 21.17 to 29.58 mm, f/3.6 to 4.6

- lens: US5574599A/example-10
- source: US5574599A
- example: Example 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.17 to 29.58
- f_number: 3.6 to 4.6
- half_field_deg: 45.6 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 10
elements and one aspheric surface. The focal length is 21.17 to 29.58 mm at f/3.6 to 4.6, with a
half field of 45.6 to 36.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.565 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 21.17 | 3.6 | 45.6 | 8.09 | 6.12 | 9.066082 |
| 2 | 25.44 | not given | not given | 4.8 | 5.38 | 12.524387 |
| 3 | 29.58 | 4.6 | 36.2 | 2.57 | 4.63 | 15.994075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.29 | 1.64 | 1.804 / 46.6 | element 1 |
| 2 | 12.62 | 5.95 | air |  |
| 3 | 18.86 | 3.28 | 1.78472 / 25.7 | element 2 |
| 4 | 29.62 | d4 | air | asphere |
| 5 | 88.19 | 2.9 | 1.58313 / 59.4 | element 3 |
| 6 | -24.77 | 0.25 | air |  |
| 7 | 18.49 | 5.04 | 1.6393 / 44.9 | element 4 |
| 8 | -13.46 | 1.89 | 1.8061 / 41 | element 5 |
| 9 | 36.27 | 1.39 | air |  |
| 10 | 20.69 | 1.13 | air |  |
| 11 | 20.8 | 3.32 | 1.62299 / 58.2 | element 6 |
| 12 | -19.82 | 1.26 | 1.80518 / 25.4 | element 7 |
| 13 | 19.92 | 1.01 | air |  |
| 14 | 111.24 | 2.9 | 1.64769 / 33.8 | element 8 |
| 15 | -17.72 | d15 | air |  |
| 16 | 130.36 | 3.15 | 1.80518 / 25.4 | element 9 |
| 17 | -55.73 | 4.05 | air |  |
| 18 | -13.96 | 1.51 | 1.7725 / 49.6 | element 10 |
| 19 | -81.13 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -9.67E-06 | -6.17E-08 | -2.33E-10 | 2.92E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.17 | mm | 0.0847 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 25.44 | mm | 0.102 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 29.58 | mm | 0.118 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
