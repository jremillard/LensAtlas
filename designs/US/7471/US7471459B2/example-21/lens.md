# Zoom lens, 6 elements, 7.06 to 20.32 mm, f/2.85 to 4.57

- lens: US7471459B2/example-21
- source: US7471459B2
- example: Example 21, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.06 to 20.32
- f_number: 2.85 to 4.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 3 aspheric surfaces. The focal length is 7.06 to 20.32 mm at
f/2.85 to 4.57. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 7.06 | 2.85 | not given | 16.27 | 4.19 | 6.31 |
| 2 | 11.91 | 3.5 | not given | 6.63 | 5.17 | 9.31 |
| 3 | 20.32 | 4.57 | not given | 0.5 | 5.76 | 15.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -124.287 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 6.538 | 1.6 | air | asphere |
| 3 | 10.605 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 25.227 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.394 | 2 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -30.898 | 0.1 | air | asphere |
| 8 | 6.209 | 1.5 | 1.56883 / 56.36 | element 4 |
| 9 | 6.845 | 0.5 | 1.92286 / 20.88 | element 5 |
| 10 | 4.023 | d10 | air |  |
| 11 | 17.797 | 1.7 | 1.48749 / 70.23 | element 6 |
| 12 | -45.659 | d12 | air |  |
| 13 | infinity | 0.86 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.041 | -2.22413E-04 | -4.77806E-06 | 4.40948E-08 | -5.2214E-09 |
| 6 | -0.467 | -2.12378E-04 | -2.05472E-06 | -4.0723E-08 | 0 |
| 7 | -10.674 | 2.56263E-05 | -1.58388E-06 | 6.68314E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.06 | mm | 0.0282 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 11.91 | mm | 0.0476 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 20.32 | mm | 0.0813 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
