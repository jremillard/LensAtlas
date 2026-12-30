# Zoom lens, 17 elements, 11.32 to 86.46 mm, f/1.25 to 2.01

- lens: US5061051A/example-6
- source: US5061051A
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.32 to 86.46
- f_number: 1.25 to 2.01
- half_field_deg: 27.4 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 17 elements with
spherical surfaces only. The focal length is 11.32 to 86.46 mm at f/1.25 to 2.01, with a half field
of 27.4 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.4 behind surface 17, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 11.32 | 1.25 | 27.4 | 0.8000 | 32.2426 | 2.8574 | 7.716136 |
| 2 | 31.42 | not given | not given | 21.1517 | 8.8655 | 5.8828 | 7.67603 |
| 3 | 86.46 | 2.01 | 3.5 | 32.5996 | 2.7628 | 0.5376 | 7.605588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.371 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 48.75 | 8.3 | 1.713 / 53.9 | element 2 |
| 3 | -200.136 | 0.2 | air |  |
| 4 | 41.497 | 4.7 | 1.713 / 53.9 | element 3 |
| 5 | 111.745 | d5 | air |  |
| 6 | 49.466 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 14.825 | 5.5 | air |  |
| 8 | -19.621 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 19.63 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | 40027.23 | d10 | air |  |
| 11 | -24.197 | 0.75 | 1.6968 / 55.5 | element 7 |
| 12 | 84.04 | 1.8 | 1.84666 / 23.9 | element 8 |
| 13 | -1052.816 | d13 | air |  |
| 14 | -998.172 | 2.8 | 1.62299 / 58.2 | element 9 |
| 15 | -54.206 | 0.2 | air |  |
| 16 | 483.696 | 5.6 | 1.6968 / 55.5 | element 10 |
| 17 | -30.697 | 3.1 | air |  |
| 18 | 38.513 | 6.9 | 1.65844 / 50.9 | element 11 |
| 19 | -38.5 | 1 | 1.80518 / 25.4 | element 12 |
| 20 | -88.465 | 2.1 | air |  |
| 21 | -31.712 | 1 | 1.84666 / 23.8 | element 13 |
| 22 | -204.4 | 0.2 | air |  |
| 23 | 22.205 | 4 | 1.58913 / 61.2 | element 14 |
| 24 | 43.58 | 10.95 | air |  |
| 25 | 61.36 | 3 | 1.48749 / 70.2 | element 15 |
| 26 | -61.367 | 0.2 | air |  |
| 27 | 34.317 | 0.8 | 1.834 / 37.2 | element 16 |
| 28 | 11.677 | 2.45 | air |  |
| 29 | 14.984 | 6.3 | 1.62299 / 58.2 | element 17 |
| 30 | -80.369 | 5 | air |  |
| 31 | infinity | 5.9 | 1.51633 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.32 | mm | 0.0453 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 31.42 | mm | 0.126 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 86.46 | mm | 0.346 | printed | lens table of Example 6 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.45 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -38.23 | mm | 0.306 | printed | lens table of Example 6 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 29.35 | mm | 0.235 | printed | lens table of Example 6 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 30 |  | 38.55 | mm | 0.308 | printed | lens table of Example 6 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 24 |  | 69.14 | mm | 0.553 | printed | lens table of Example 6 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 25 to 30 |  | 46.68 | mm | 0.373 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a back focal length of 7.72 mm (from the last surface of the table), a total
  length of 122.22 mm and the exit pupil -101.8 mm from the image.
- The index of element 10 (surface 16) is printed as 1.68680 with Abbe number 55.5. Taken as
  1.69680, the glass of elements 5 and 8 of the other examples: then the fourth group has its
  printed focal length of 29.35 mm (with 1.68680 it would be 29.64 mm), and the focal lengths and
  the back focal length of 7.72 mm agree.
- The patent prints 38.55 mm for the focal length of the first group, the same number as for the
  fifth. The table gives 58.4 mm, as in the other examples.
