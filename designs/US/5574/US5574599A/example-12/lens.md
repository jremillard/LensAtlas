# Zoom lens, 10 elements, 21.42 to 29.48 mm, f/3.6 to 4.6

- lens: US5574599A/example-12
- source: US5574599A
- example: Example 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.42 to 29.48
- f_number: 3.6 to 4.6
- half_field_deg: 45.3 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 10
elements and one aspheric surface. The focal length is 21.42 to 29.48 mm at f/3.6 to 4.6, with a
half field of 45.3 to 36.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 21.42 | 3.6 | 45.3 | 8.6 | 6.05 | 10.026627 |
| 2 | 25.52 | not given | not given | 4.99 | 5.57 | 13.155408 |
| 3 | 29.48 | 4.6 | 36.2 | 2.5 | 5.08 | 16.303713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 462.84 | 1.39 | 1.834 / 37.2 | element 1 |
| 2 | 16.56 | 3.36 | air |  |
| 3 | 46.27 | 1.26 | 1.6968 / 55.5 | element 2 |
| 4 | 20.33 | 1.88 | air |  |
| 5 | 20.44 | 4.03 | 1.80518 / 25.4 | element 3 |
| 6 | 76.19 | d6 | air |  |
| 7 | -2143.42 | 3.78 | 1.51633 / 64.2 | element 4 |
| 8 | -27.09 | 0.25 | air |  |
| 9 | 18.3 | 5.29 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -22.63 | 1.13 | 1.80518 / 25.4 | element 6 |
| 11 | -91.98 | 2.02 | air |  |
| 12 | infinity | 2.9 | air | stop |
| 13 | 88.01 | 1.26 | 1.80518 / 25.4 | element 7 |
| 14 | 19.53 | 1.01 | air |  |
| 15 | 84.29 | 2.9 | 1.6393 / 44.9 | element 8 |
| 16 | -20.06 | d16 | air |  |
| 17 | -47.55 | 2.52 | 1.64769 / 33.8 | element 9 |
| 18 | -22.68 | 3.39 | air |  |
| 19 | -12.03 | 1.51 | 1.713 / 53.8 | element 10 |
| 20 | -51.94 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.82E-05 | -2.14E-07 | 7.04E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.42 | mm | 0.0857 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 25.52 | mm | 0.102 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 29.48 | mm | 0.118 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
