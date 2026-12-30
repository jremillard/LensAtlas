# Zoom lens, 8 elements, 4.3 to 12.273 mm, f/2.721 to 4.937

- lens: US8699145B2/example-4-lens-table-4
- source: US8699145B2
- example: Example 4 lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 12.273
- f_number: 2.721 to 4.937
- half_field_deg: 32.6 to 12.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 8 elements and 9 aspheric
surfaces. The focal length is 4.3 to 12.273 mm at f/2.721 to 4.937, with a half field of 32.6 to
12.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.721 | 32.6 | 1.1 | 8.74 | 2.3 |
| 2 | 8 | 3.829 | 18.97 | 2.96 | 3.133 | 6.047 |
| 3 | 12.273 | 4.937 | 12.63 | 1.096 | 1.395 | 9.649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.303 | 0.75 | 1.72 / 50.3 | element 1 |
| 2 | 12.139 | 1 | air |  |
| 3 | 20.912 | 1.5 | 1.62004 / 36.3 | element 2, asphere |
| 4 | 28.372 | 1.5 | air | asphere |
| 5 | infinity | 7.5 | 1.713 / 53.9 |  |
| 6 | infinity | d6 | air |  |
| 7 | 15.778 | 1.15 | 1.585 / 29 | element 3, asphere |
| 8 | -28.227 | 0.46 | air | asphere |
| 9 | -5.584 | 0.58 | 1.48749 / 70.4 | element 4 |
| 10 | 14.827 | d10 | air |  |
| 11 | infinity | 0.13 | air | stop |
| 12 | 3.056 | 1.84 | 1.497 / 81.6 | element 5, asphere |
| 13 | -10.787 | 0.06 | air | asphere |
| 14 | 6.798 | 1 | 1.618 / 63.4 | element 6, asphere |
| 15 | -14.204 | 0.6 | 1.834 / 37.3 | element 7 |
| 16 | 3.969 | d16 | air | asphere |
| 17 | -27.497 | 0.85 | 1.585 / 29 | element 8 |
| 18 | -11.087 | 0.37 | air | asphere |
| 19 | infinity | 0.368 | 1.51633 / 64.1 |  |
| 20 | infinity | 3.5743 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.264297 | 2.988993E-04 | 9.851433E-07 | -1.952113E-08 | 1.29708E-09 | 0 | 0 | 0 |
| 4 | -0.09452414 | 1.216176E-04 | 1.787719E-06 | 0 | 0 | 0 | 0 | 0 |
| 7 | -34.01524 | -1.158674E-03 | -1.159193E-04 | -2.525073E-06 | 8.456085E-07 | 7.028339E-08 | -3.470701E-09 | 0 |
| 8 | 83.18965 | -2.596123E-03 | -7.588712E-05 | 7.099053E-06 | 1.41999E-06 | 0 | 0 | 0 |
| 12 | -0.8779749 | 2.04308E-03 | 7.878284E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2.724983 | -3.644963E-04 | -6.892097E-05 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.041445 | -3.942873E-04 | -6.020295E-05 | -1.537556E-05 | -3.842226E-06 | 0 | 0 | 0 |
| 16 | 1.194753 | 3.344424E-03 | 8.763346E-04 | 4.251334E-05 | -3.70597E-06 | -4.65601E-06 | -1.740505E-06 | 1.953234E-06 |
| 18 | -0.2499241 | -5.758253E-04 | -2.173904E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.0172 | printed | lens table of Example 4 lens table 4 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | lens table of Example 4 lens table 4 in text.md |
| f_3 | focal length | position 3 | 12.273 | mm | 0.0491 | printed | lens table of Example 4 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
