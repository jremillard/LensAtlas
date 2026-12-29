# Zoom lens, 10 elements, 36.2 to 68 mm, f/2.8 to 3.6

- lens: US5035492A/example-6
- source: US5035492A
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 68
- f_number: 2.8 to 3.6
- half_field_deg: 32 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 10 elements with spherical surfaces only. The focal length is
36.2 to 68 mm at f/2.8 to 3.6, with a half field of 32 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.8 | 32 | 41.88 | 1.1 | 37.789049 |
| 2 | 50 | 3.2 | 23.3 | 18.34 | 7.83 | 37.790965 |
| 3 | 68 | 3.6 | 17.3 | 2 | 16.61 | 37.78827 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.074 | 2 | 1.79952 / 42.2 | element 1 |
| 2 | 26.111 | 8.17 | air |  |
| 3 | 569.99 | 1.9 | 1.7725 / 49.6 | element 2 |
| 4 | 121.96 | 0.1 | air |  |
| 5 | 35.687 | 4.73 | 1.80518 / 25.4 | element 3 |
| 6 | 68.451 | 0.2 | 1.58921 / 41.1 | element 4 |
| 7 | 68.451 | d7 | air |  |
| 8 | 34.351 | 3.87 | 1.7725 / 49.6 | element 5 |
| 9 | -405.893 | 2.7 | air |  |
| 10 | 26.06 | 3.47 | 1.7725 / 49.6 | element 6 |
| 11 | 120.217 | 0.91 | air |  |
| 12 | -142.298 | 7 | 1.80518 / 25.4 | element 7 |
| 13 | 18.32 | 4.78 | air |  |
| 14 | 136.211 | 2.84 | 1.58144 / 40.7 | element 8 |
| 15 | -34.654 | d15 | air |  |
| 16 | 207.252 | 1.92 | 1.6727 / 32.1 | element 9 |
| 17 | -224.694 | 0 | air |  |
| 18 | -224.694 | 1.5 | 1.6968 / 55.5 | element 10 |
| 19 | 95.103 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8 | mm | 0.151 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.8 | mm | 0.151 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.8 | mm | 0.151 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group, in front of surface
  16, and moves on its own when zooming. Its place is not printed.
