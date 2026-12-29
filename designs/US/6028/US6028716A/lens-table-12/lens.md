# Zoom lens, 12 elements, 28.74 to 101.17 mm, f/4.33 to 9

- lens: US6028716A/lens-table-12
- source: US6028716A
- example: Lens table 12, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.74 to 101.17
- f_number: 4.33 to 9
- half_field_deg: 37 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and one
aspheric surface. The focal length is 28.74 to 101.17 mm at f/4.33 to 9, with a half field of 37 to
12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.74 | 4.33 | 37 | 1.05 | 11.24 | 1.47 | 12.97 | 7.137289 |
| 2 | 53.92 | not given | not given | 2.26 | 6.44 | 4.14 | 5.1 | 28.687581 |
| 3 | 101.17 | 9 | 12.05 | 4.97 | 0.85 | 6.17 | 0.8 | 61.984635 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 639.62 | 2.5 | 1.51633 / 64.2 | element 1 |
| 2 | -56.09 | d2 | air |  |
| 3 | -41.05 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 19.48 | 1.64 | air |  |
| 5 | 23.15 | 2.75 | 1.84665 / 23.8 | element 3 |
| 6 | 160.15 | d6 | air |  |
| 7 | 15.9 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 11.73 | 4.8 | 1.48749 / 70.2 | element 5 |
| 9 | -21.42 | 0.9 | 1.84665 / 23.8 | element 6 |
| 10 | -28.84 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | -27.14 | 1.6 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -48.22 | 1.36 | air |  |
| 14 | -38.16 | 2 | 1.65159 / 58.5 | element 8 |
| 15 | -26.71 | 3.5 | 1.77249 / 49.6 | element 9 |
| 16 | -15.71 | d16 | air |  |
| 17 | -34.31 | 2.3 | 1.84665 / 23.8 | element 10 |
| 18 | -21.84 | 0.91 | air |  |
| 19 | -32.78 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -58.16 | 3.21 | air |  |
| 21 | -18.28 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 223.19 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 4.415 | -4.331E-05 | -1.859E-07 | -6.129E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.74 | mm | 0.115 | printed | lens table of Lens table 12 in text.md |
| f_2 | focal length | position 2 | 53.92 | mm | 0.216 | printed | lens table of Lens table 12 in text.md |
| f_3 | focal length | position 3 | 101.17 | mm | 0.405 | printed | lens table of Lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
