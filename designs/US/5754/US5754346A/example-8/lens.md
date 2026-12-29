# Zoom lens, 10 elements, 1 to 7.76 mm, f/1.85 to 2.18

- lens: US5754346A/example-8
- source: US5754346A
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.76
- f_number: 1.85 to 2.18
- half_field_deg: 34.65 to 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 1 to 7.76 mm at f/1.85 to 2.18, with a half field of 34.65 to
5.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.65 | 0.17 | 3.67 | 1.61 | 0.881183 |
| 2 | 4.21 | not given | not given | 2.44 | 0.73 | 0.93 | 2.222706 |
| 3 | 7.76 | 2.18 | 5.1 | 3.41 | 0.34 | 0.98 | 1.594437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.653 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 5.012 | 0.29 | air |  |
| 3 | 8.979 | 0.65 | 1.6968 / 55.5 | element 2 |
| 4 | -42.221 | 0.04 | air |  |
| 5 | 3.99 | 0.7 | 1.6968 / 55.5 | element 3 |
| 6 | 76.537 | d6 | air |  |
| 7 | 12.126 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.393 | 0.47 | air |  |
| 9 | -2.895 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 1.78 | 0.22 | air |  |
| 11 | 2.323 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 17.726 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 5.632 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -4.605 | d15 | air |  |
| 16 | 4.658 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 1.971 | 0.73 | 1.51633 / 64.2 | element 9 |
| 18 | -4.748 | 0.22 | air |  |
| 19 | -188.79 | 0.41 | 1.48749 / 70.2 | element 10 |
| 20 | -3.969 | 1.08 | air |  |
| 21 | infinity | 1.08 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000870217 | -1.01525E-02 | -6.01863E-04 | -3.79022E-05 | -6.64041E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 4.21 | mm | 0.0168 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 7.76 | mm | 0.031 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
