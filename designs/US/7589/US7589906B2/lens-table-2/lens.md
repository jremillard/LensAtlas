# Zoom lens, 7 elements, 7.9 to 22.8 mm, f/2.88 to 5.35

- lens: US7589906B2/lens-table-2
- source: US7589906B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.9 to 22.8
- f_number: 2.88 to 5.35
- half_field_deg: 29.1 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 7 elements and 3 aspheric surfaces. The focal length is 7.9 to
22.8 mm at f/2.88 to 5.35, with a half field of 29.1 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 7.9 | 2.88 | 29.1 | 16.01 | 5.77 | 1.64 | 1.493448 |
| 2 | 19.51 | not given | not given | 2.72 | 5.96 | 8.88 | 1.506666 |
| 3 | 22.8 | 5.35 | 10.9 | 1.42 | 6 | 10.94 | 1.473999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.602 | 1.6 | 1.882997 / 40.8 | element 1 |
| 2 | 5.999 | 1.45 | air | asphere |
| 3 | 9.486 | 2 | 1.805181 / 25.4 | element 2 |
| 4 | 37.373 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 10.658 | 1.82 | 1.80238 / 40.6 | element 3, asphere |
| 7 | -28.466 | 1.51 | 1.84666 / 23.9 | element 4 |
| 8 | 13.869 | 0.69 | air |  |
| 9 | 8.936 | 2.35 | 1.48749 / 70.2 | element 5 |
| 10 | -8.791 | d10 | air |  |
| 11 | -6.441 | 2 | 1.68378 / 31.1 | element 6, asphere |
| 12 | -4.141 | 0.9 | 1.882997 / 40.8 | element 7 |
| 13 | -13.262 | d13 | air |  |
| 14 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.68398 | 1.26038E-03 | -2.08003E-05 | 4.46814E-07 | -4.86921E-09 |
| 6 | -2.42518 | -1.05442E-04 | -4.69148E-06 | -4.69208E-07 | 9.88667E-09 |
| 11 | 0 | -3.66437E-04 | -1.18989E-04 | 1.5797E-05 | -1.05192E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.9 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 19.51 | mm | 0.078 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 22.8 | mm | 0.0912 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
