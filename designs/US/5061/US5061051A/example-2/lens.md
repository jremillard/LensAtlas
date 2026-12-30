# Zoom lens, 15 elements, 11.32 to 86.34 mm, f/1.25 to 2

- lens: US5061051A/example-2
- source: US5061051A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.32 to 86.34
- f_number: 1.25 to 2
- half_field_deg: 27.4 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.32 to 86.34 mm at f/1.25 to 2, with a half field of
27.4 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.3 behind surface 16, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 11.32 | 1.25 | 27.4 | 0.8000 | 31.9801 | 3.3199 | 8.240328 |
| 2 | 31.45 | not given | not given | 21.1648 | 8.7658 | 6.1694 | 8.203305 |
| 3 | 86.34 | 2 | 3.5 | 32.6200 | 2.5964 | 0.8836 | 8.128202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.878 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 49.172 | 8.5 | 1.713 / 53.9 | element 2 |
| 3 | -173.378 | 0.2 | air |  |
| 4 | 40.62 | 4.7 | 1.713 / 53.9 | element 3 |
| 5 | 102.394 | d5 | air |  |
| 6 | 44.496 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 14.363 | 5.4 | air |  |
| 8 | -18.79 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | 18.79 | 3.1 | 1.84666 / 23.8 | element 6 |
| 10 | -689.451 | d10 | air |  |
| 11 | -21.266 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -121.802 | d12 | air |  |
| 13 | -100 | 2.7 | 1.62299 / 58.2 | element 8 |
| 14 | -36.645 | 0.2 | air |  |
| 15 | 319.107 | 6.2 | 1.62299 / 58.2 | element 9 |
| 16 | -28.021 | 2.9 | air |  |
| 17 | 44.722 | 5.4 | 1.713 / 53.9 | element 10 |
| 18 | -88.279 | 2.2 | air |  |
| 19 | -31.944 | 1.2 | 1.84666 / 23.8 | element 11 |
| 20 | -312.122 | 0.2 | air |  |
| 21 | 26.234 | 3.7 | 1.58913 / 61.2 | element 12 |
| 22 | 47.437 | 13.44 | air |  |
| 23 | 51.066 | 3.8 | 1.48749 / 70.2 | element 13 |
| 24 | -51.066 | 0.2 | air |  |
| 25 | 27.119 | 1 | 1.834 / 37.2 | element 14 |
| 26 | 11.799 | 2.16 | air |  |
| 27 | 13.857 | 6.2 | 1.51644 / 64.1 | element 15 |
| 28 | -107.018 | 5 | air |  |
| 29 | infinity | 5.1 | 1.51644 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.32 | mm | 0.0453 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 31.45 | mm | 0.126 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 86.34 | mm | 0.345 | printed | lens table of Example 2 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 58.46 | mm | 0.468 | printed | lens table of Example 2 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.57 | mm | 0.117 | printed | lens table of Example 2 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 12 |  | -37.1 | mm | 0.297 | printed | lens table of Example 2 in text.md |
| f_g4 | focal length, fourth group, surfaces 13 to 16 |  | 29.21 | mm | 0.234 | printed | lens table of Example 2 in text.md |
| f_g5 | focal length, fifth group, surfaces 17 to 28 |  | 38.4 | mm | 0.307 | printed | lens table of Example 2 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 17 to 22 |  | 83.96 | mm | 0.672 | printed | lens table of Example 2 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 23 to 28 |  | 43.49 | mm | 0.348 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a back focal length of 8.26 mm (from the last surface of the table), a total
  length of 131.96 mm and the exit pupil -105.6 mm from the image.
