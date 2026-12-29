# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7

- lens: US5283693A/embodiment-29
- source: US5283693A
- example: Embodiment 29, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 8 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 17.703 | 8.55 | 35.606789 |
| 2 | 49.5 | 5.2 | not given | 8.323 | 17.888 | 35.61468 |
| 3 | 68 | 5.7 | not given | 1.5 | 30.717 | 35.630792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.565 | 1.507 | 1.765 / 46.25 | element 1, asphere |
| 2 | 17.607 | 4.515 | air |  |
| 3 | 41.31 | 4.302 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 82.31 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.278 | 6.011 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -221.823 | 4.267 | air |  |
| 8 | -68.015 | 2.594 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 875.021 | d9 | air | asphere |
| 10 | 34.758 | 2 | 1.7552 / 27.51 | element 5, asphere |
| 11 | 29.194 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.7731E-05 | -1.0982E-07 | 1.1929E-09 | -4.0535E-12 | 1.2135E-14 |
| 3 | 0 | -8.2529E-05 | 2.7813E-08 | -3.1102E-09 | -1.3616E-11 | 9.5625E-15 |
| 4 | 0 | -8.4387E-05 | 2.1176E-07 | -7.4734E-09 | 5.8122E-11 | -2.2717E-13 |
| 6 | 0 | -7.0369E-06 | -3.5083E-08 | 4.9031E-10 | -3.8404E-12 | 2.3192E-14 |
| 8 | 0 | 6.8624E-05 | 6.3897E-08 | -5.3458E-09 | -5.4137E-13 | -1.6173E-13 |
| 9 | 0 | 1.4204E-04 | 3.2873E-07 | 2.0931E-09 | -1.6561E-11 | -4.0395E-13 |
| 10 | 0 | -3.0712E-06 | 2.0768E-08 | -5.8742E-11 | -4.3198E-13 | 1.8586E-15 |
| 11 | 0 | -1.7476E-07 | -2.9334E-08 | 1.5554E-10 | 1.2142E-12 | -1.1719E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 29 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the number 29 to this table and to the next one. This is the first of the two.
