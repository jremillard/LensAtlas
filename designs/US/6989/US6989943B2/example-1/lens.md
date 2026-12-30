# Zoom lens, 9 elements, 5.99 to 21.08 mm, f/2.88 to 5.5

- lens: US6989943B2/example-1
- source: US6989943B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.99 to 21.08
- f_number: 2.88 to 5.5
- half_field_deg: 37.2 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having zoom lens system". It has 9 elements and 2 aspheric surfaces. The focal length is 5.99 to
21.08 mm at f/2.88 to 5.5, with a half field of 37.2 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.99 | 2.88 | 37.2 | 25.29 | 4.17 | 6.36 | 1.385796 |
| 2 | 13.59 | not given | not given | 7.5 | 4.11 | 15.53 | 1.364296 |
| 3 | 21.08 | 5.5 | 12.2 | 2.51 | 3.65 | 24.58 | 1.34268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.109 | 1.7 | 1.882997 / 40.8 | element 1 |
| 2 | 10.667 | 2.38 | air | asphere |
| 3 | 56.02 | 1 | 1.882997 / 40.8 | element 2 |
| 4 | 8.807 | 2.53 | air |  |
| 5 | 13.612 | 2.7 | 1.84666 / 23.9 | element 3 |
| 6 | 62.331 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 8.84 | 2.3 | 1.583126 / 59.4 | element 4 |
| 9 | -175.866 | 0.97 | air |  |
| 10 | 10.174 | 2.89 | 1.72727 / 40.6 | element 5, asphere |
| 11 | -11.872 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.796 | d12 | air |  |
| 13 | 19.49 | 0.6 | 1.804 / 46.6 | element 7 |
| 14 | 11.945 | 2.07 | 1.51633 / 64.1 | element 8 |
| 15 | -43.377 | d15 | air |  |
| 16 | 20.962 | 1.65 | 1.583126 / 59.4 | element 9 |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 2 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.2952 | 4.93678E-05 | -1.03121E-06 | 5.09531E-10 | -3.75769E-11 |
| 10 | -0.723181 | -1.19087E-04 | -2.26946E-06 | -1.80388E-07 | -3.39752E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.99 | mm | 0.024 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.59 | mm | 0.0544 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 21.08 | mm | 0.0843 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
