# Zoom lens, 8 elements, 36.1 to 68 mm, f/3.6 to 6.8

- lens: US4836660A/example-2
- source: US4836660A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 3.6 to 6.8
- half_field_deg: 31.4 to 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for compact
camera". It has 8 elements and one aspheric surface. The focal length is 36.1 to 68 mm at f/3.6 to
6.8, with a half field of 31.4 to 17.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 36.1 | 3.6 | 31.4 | 11.57 | 13.011348 |
| 2 | 50 | 5 | 23.7 | 6.92 | 27.737983 |
| 3 | 68 | 6.8 | 17.9 | 3.72 | 46.853499 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.591 | 1.63 | 1.744 / 44.7 | element 1 |
| 2 | 100.449 | 1.56 | air |  |
| 3 | -21.079 | 1.3 | 1.83481 / 42.7 | element 2 |
| 4 | -38.056 | 0.51 | air |  |
| 5 | -21.057 | 6.5 | 1.7725 / 49.6 | element 3 |
| 6 | -21.354 | 2.21 | air |  |
| 7 | 25.315 | 4.26 | 1.51742 / 52.4 | element 4 |
| 8 | -10.575 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -18.319 | d9 | air |  |
| 10 | -41.652 | 0.5 | 1.54814 / 45.8 | element 6, asphere |
| 11 | -41.652 | 2.7 | 1.80518 / 25.4 | element 7 |
| 12 | -18.804 | 2.86 | air |  |
| 13 | -10.71 | 1.2 | 1.883 / 40.8 | element 8 |
| 14 | -59.292 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 5.2816E-05 | 4.9555E-07 | -3.0922E-09 | 6.2463E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13 | mm | 0.052 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.7 | mm | 0.111 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.74 | mm | 0.187 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
