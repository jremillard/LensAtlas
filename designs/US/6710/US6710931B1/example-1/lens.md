# Zoom projection lens, 10 elements, 28.9 to 86.9 mm, f/3.85 to 5.88

- lens: US6710931B1/example-1
- source: US6710931B1
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 86.9
- f_number: 3.85 to 5.88
- half_field_deg: 36.8 to 14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.9 to 86.9 mm at f/3.85 to 5.88, with a half field of 36.8 to 14
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.85 | 36.8 | 34.63 | 2.02 | 14.07 | 39.315951 |
| 2 | 50.07 | not given | not given | 12.75 | 7.12 | 8.97 | 12.98 |
| 3 | 86.9 | 5.88 | 14 | 1.1 | 12.75 | 3.34 | 36.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.02 | 1.8 | 1.622992 / 58.2 | element 1 |
| 2 | 18.658 | 9.38 | air |  |
| 3 | -87.765 | 1.6 | 1.603112 / 60.6 | element 2 |
| 4 | 40.889 | 0.15 | air |  |
| 5 | 28.885 | 2.7 | 1.84666 / 23.8 | element 3 |
| 6 | 52.234 | d6 | air |  |
| 7 | 53.877 | 1.95 | 1.670029 / 47.2 | element 4 |
| 8 | -202.578 | 0.15 | air |  |
| 9 | 26.488 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.343 | 5.16 | 1.603112 / 60.6 | element 6 |
| 11 | -108.654 | d11 | air |  |
| 12 | infinity | 1.62 | air | stop |
| 13 | -65.732 | 0.8 | 1.647689 / 33.8 | element 7 |
| 14 | 13.285 | 2.77 | 1.761821 / 26.5 | element 8 |
| 15 | 42.673 | d15 | air |  |
| 16 | -126.063 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | -390.038 | 0.34 | air | asphere |
| 18 | -175.779 | 2.32 | 1.51633 / 64.1 | element 10 |
| 19 | -30.398 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.85409E-05 | 1.98751E-08 | 4.89571E-10 | -3.02884E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.07 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 86.9 | mm | 0.348 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
