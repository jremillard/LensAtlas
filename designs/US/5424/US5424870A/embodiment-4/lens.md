# Zoom lens, 6 elements, 39.3 to 87.3 mm, f/3.9 to 7

- lens: US5424870A/embodiment-4
- source: US5424870A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.9 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 6 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/3.9 to 7. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.9 | not given | 2 | 13.12 | 7.065338 |
| 2 | 58.6 | 5.3 | not given | 5.5 | 8.172 | 21.478383 |
| 3 | 87.3 | 7 | not given | 10 | 4.3 | 40.580932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.339 | 2.6 | 1.5168 / 64.2 | element 1 |
| 2 | 31.075 | 2.4 | air | asphere |
| 3 | -52.455 | 1.7 | 1.84666 / 23.82 | element 2 |
| 4 | -68.541 | d4 | air |  |
| 5 | -25.821 | 3.3 | 1.8335 / 21 | element 3, asphere |
| 6 | -38.835 | 5 | air |  |
| 7 | 40.335 | 2.801 | 1.5168 / 64.2 | element 4 |
| 8 | -19.989 | d8 | air | asphere |
| 9 | -13.143 | 1.5 | 1.713 / 53.93 | element 5, asphere |
| 10 | 355.254 | 1.8 | air | asphere |
| 11 | -374.134 | 2.3 | 1.62004 / 36.32 | element 6, asphere |
| 12 | -55.723 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.00582 | -8.3604E-07 | -6.8614E-09 | -6.4454E-10 | 2.7E-17 | -4.9386E-13 |
| 5 | 2.0305 | -1.3069E-05 | 3.5743E-07 | -1.19422E-08 | 2.7E-17 | -4.9386E-13 |
| 8 | -1.99951 | -8.9316E-07 | 2.8996E-08 | 2.8778E-09 | -1.2116E-11 | -4.9386E-13 |
| 9 | -1.068561 | -6.8634E-06 | 3.8098E-07 | 5.9081E-09 | -1.1493E-10 | 5.3816E-13 |
| 10 | -14.671 | -2.0164E-05 | 4.2152E-07 | -5.2507E-10 | -1.6393E-11 | 6.5682E-14 |
| 11 | 0.2703 | -3.7698E-06 | 3.9939E-08 | 2.3294E-10 | -1.6393E-11 | 6.5682E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
