# Zoom lens, 9 elements, 36.2 to 68 mm, f/2.8

- lens: US4844599A/example-3
- source: US4844599A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 68
- f_number: 2.8
- half_field_deg: 32 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 9 elements and one aspheric surface. The focal length is 36.2
to 68 mm at f/2.8, with a half field of 32 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 32 | 41 | 1.5 | 38.56801 |
| 2 | 50 | 2.8 | 23.4 | 18 | 9.18 | 38.562198 |
| 3 | 68 | 2.8 | 17.4 | 2.03 | 19.2 | 38.550323 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.738 | 1.85 | 1.79952 / 42.2 | element 1 |
| 2 | 24.613 | 9.53 | air |  |
| 3 | -400.662 | 1.75 | 1.7725 / 49.6 | element 2 |
| 4 | 147.834 | 0.1 | air |  |
| 5 | 39.374 | 4.48 | 1.80518 / 25.4 | element 3 |
| 6 | 84.698 | 0.2 | 1.58921 / 41.1 | element 4 |
| 7 | 84.698 | d7 | air | asphere |
| 8 | 51.342 | 4.61 | 1.7725 / 49.6 | element 5 |
| 9 | -206.967 | 2.7 | air |  |
| 10 | 27.516 | 6.03 | 1.7725 / 49.6 | element 6 |
| 11 | -359.81 | 0.77 | air |  |
| 12 | -101.819 | 7 | 1.80518 / 25.4 | element 7 |
| 13 | 19.739 | 6.22 | air |  |
| 14 | -914.731 | 3.28 | 1.62588 / 35.7 | element 8 |
| 15 | -34.321 | d15 | air |  |
| 16 | -35 | 1.7 | 1.58913 / 61.2 | element 9 |
| 17 | -39.055 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.2413E-07 | -3.214E-09 | 7.5129E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.61 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.61 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.61 | mm | 0.154 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens unit, which is a variable
  space.
