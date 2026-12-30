# Zoom lens, 16 elements, 28.89 to 131.18 mm, f/4 to 5.66

- lens: US6061180A/example-4
- source: US6061180A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.89 to 131.18
- f_number: 4 to 5.66
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and one
aspheric surface. The focal length is 28.89 to 131.18 mm at f/4 to 5.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.89 | 4 | not given | 2 | 17.5 | 1 | 1.5 | 11.5 | 38.355791 |
| 2 | 50 | not given | not given | 13.23 | 11.67 | 6.08 | 3.78 | 6.13 | 45.731326 |
| 3 | 131.18 | 5.66 | not given | 33.51 | 2.54 | 4.45 | 7.04 | 2.51 | 52.819488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.13 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 47.978 | 8.7 | 1.62299 / 58.2 | element 2 |
| 3 | 224.073 | 0.2 | air |  |
| 4 | 45.524 | 7 | 1.713 / 53.8 | element 3 |
| 5 | 133.141 | d5 | air |  |
| 6 | 76.162 | 1.2 | 1.834 / 37.2 | element 4 |
| 7 | 13.607 | 5.9 | air |  |
| 8 | -59.519 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 46.879 | 0.2 | air |  |
| 10 | 23.797 | 4.5 | 1.84666 / 23.8 | element 6 |
| 11 | -48.376 | 0.5 | air |  |
| 12 | -35.278 | 1 | 1.7725 / 49.6 | element 7 |
| 13 | 64.416 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 26.714 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 15.581 | 4.2 | 1.60311 / 60.7 | element 9 |
| 17 | -46.708 | d17 | air |  |
| 18 | 28.636 | 3.6 | 1.51742 / 52.4 | element 10 |
| 19 | -26.013 | 1 | 1.83481 / 42.7 | element 11 |
| 20 | -375.586 | d20 | air |  |
| 21 | -48.925 | 3.1 | 1.84666 / 23.8 | element 12 |
| 22 | -15.457 | 1 | 1.72342 / 38 | element 13 |
| 23 | 56.51 | d23 | air | asphere |
| 24 | 124.26 | 4.3 | 1.58313 / 59.4 | element 14 |
| 25 | -35.522 | 0.2 | air |  |
| 26 | 43.139 | 8 | 1.51742 / 52.4 | element 15 |
| 27 | -26.719 | 2.4 | air |  |
| 28 | -25.599 | 1.4 | 1.80518 / 25.4 | element 16 |
| 29 | 224.92 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 8.12554E-06 | 2.37589E-08 | -4.61167E-11 | 3.27083E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.89 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 131.18 | mm | 0.525 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
