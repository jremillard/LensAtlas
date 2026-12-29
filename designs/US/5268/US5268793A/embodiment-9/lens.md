# Zoom lens, 9 elements, 52.2 to 5.5 mm

- lens: US5268793A/embodiment-9
- source: US5268793A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.2 to 5.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 52.2 to 5.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.2 | not given | not given | 23.002 | 1.5 | 8.7 | 1.5 | 3.26669 |
| 2 | 33 | not given | not given | 19.218 | 5.283 | 4.156 | 6.044 | 3.266525 |
| 3 | 5.5 | not given | not given | 1.001 | 23.501 | 5.693 | 4.507 | 3.266416 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.883 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 29.25 | 5.5 | 1.6968 / 56.47 | element 2 |
| 3 | -1422.839 | 0.1 | air |  |
| 4 | 24.355 | 3 | 1.6968 / 56.47 | element 3 |
| 5 | 47.58 | d5 | air |  |
| 6 | 43.604 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 6.523 | 3 | air |  |
| 8 | -38.389 | 0.9 | 1.7725 / 49.77 | element 5 |
| 9 | 28.171 | 1 | air |  |
| 10 | 12.3 | 2 | 1.8335 / 21 | element 6 |
| 11 | 23.245 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.273 | 4 | 1.67 / 57.07 | element 7 |
| 14 | -45.381 | 4.6 | air | asphere |
| 15 | 57.525 | 0.9 | 1.84666 / 23.82 | element 8 |
| 16 | 7.444 | 1 | air |  |
| 17 | 9.288 | 5 | 1.713 / 53.93 | element 9 |
| 18 | -21.777 | d18 | air | asphere |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 1.8675E-04 | -4.3673E-06 | 2.7905E-07 | -8.2852E-09 | 8.8209E-11 |
| 18 | 0 | -2.2193E-05 | 7.1876E-06 | -6.6877E-07 | 3.3669E-08 | -6.0198E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.2 | mm | 0.209 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 5.5 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
