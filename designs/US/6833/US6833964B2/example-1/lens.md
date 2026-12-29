# Zoom lens, 7 elements, 5.97 to 16.88 mm, f/2.87 to 5.22

- lens: US6833964B2/example-1
- source: US6833964B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.87 to 5.22
- half_field_deg: 32.1 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 5.97 to 16.88 mm at f/2.87 to 5.22, with a half field of 32.1
to 11.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.87 | 32.1 | 13.451 | 5.078 | 2.145023 |
| 2 | 10 | not given | not given | 6.223 | 9.655 | 2.14472 |
| 3 | 16.88 | 5.22 | 11.65 | 1.853 | 17.474 | 2.143411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1828 | 1.1 | 1.834 / 37.17 | element 1 |
| 2 | 7.3466 | 1.75 | air |  |
| 3 | -143.678 | 1 | 1.804 / 46.58 | element 2 |
| 4 | 10.5443 | 0.8 | air |  |
| 5 | 10.4893 | 2.3 | 1.80518 / 25.43 | element 3 |
| 6 | 120.8022 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 9.692 | 2 | 1.58313 / 59.62 | element 4, asphere |
| 9 | -22.1432 | 0.1 | air |  |
| 10 | 7.4756 | 2.55 | 1.804 / 46.58 | element 5 |
| 11 | -9.4517 | 0.9 | 1.69895 / 30.13 | element 6 |
| 12 | 3.8988 | d12 | air |  |
| 13 | 25.703 | 2.5 | 1.58313 / 59.62 | element 7, asphere |
| 14 | -13.609 | 0.6 | air |  |
| 15 | infinity | 2.17 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.9643 | -4.4432E-05 | -1.037E-05 | 1.3375E-06 | -8.9536E-08 |
| 13 | 15.8196 | -4.5173E-04 | 2.2717E-05 | -1.5258E-06 | 3.3056E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
