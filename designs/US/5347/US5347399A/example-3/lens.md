# Zoom lens, 12 elements, 103 to 289.96 mm, f/4.6 to 5.7

- lens: US5347399A/example-3
- source: US5347399A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 289.96
- f_number: 4.6 to 5.7
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103 to 289.96 mm at f/4.6 to 5.7, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.8 | 3 | 44.31 | 43.9 | 51.664088 |
| 2 | 210 | 5.1 | 5.8 | 19.97 | 17.28 | 44.74 | 60.875584 |
| 3 | 289.96 | 5.7 | 4.2 | 23.73 | 3 | 45.46 | 70.63669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.506 | 8.03 | 1.51633 / 64.1 | element 1 |
| 2 | -187.913 | 0.2 | air |  |
| 3 | 104.658 | 6.68 | 1.48749 / 70.2 | element 2 |
| 4 | -170.111 | 1.8 | air |  |
| 5 | -136.031 | 2.3 | 1.80518 / 25.4 | element 3 |
| 6 | 976.036 | d6 | air |  |
| 7 | 500.974 | 5.06 | 1.80518 / 25.4 | element 4 |
| 8 | -44.147 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 52.192 | 4.41 | air |  |
| 10 | -46.818 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 241.997 | d11 | air |  |
| 12 | 56.851 | 4.88 | 1.60311 / 60.7 | element 7 |
| 13 | -135.202 | 0.2 | air |  |
| 14 | 41.396 | 6 | 1.48749 / 70.2 | element 8 |
| 15 | -75.589 | 1.5 | 1.80518 / 25.4 | element 9 |
| 16 | 225.333 | d16 | air |  |
| 17 | 47.815 | 2.93 | 1.58144 / 40.8 | element 10 |
| 18 | 343.172 | 2.05 | air |  |
| 19 | -30.524 | 1.5 | 1.8061 / 40.9 | element 11 |
| 20 | 38.653 | 4.2 | 1.76182 / 26.5 | element 12 |
| 21 | -95.907 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.68 | mm | 0.207 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 210 | mm | 0.84 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.89 | mm | 0.244 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 289.96 | mm | 1.16 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.69 | mm | 0.283 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
