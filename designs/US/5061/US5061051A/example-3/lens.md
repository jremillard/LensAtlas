# Zoom lens, 16 elements, 11.33 to 86.37 mm, f/1.25 to 2.01

- lens: US5061051A/example-3
- source: US5061051A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 86.37
- f_number: 1.25 to 2.01
- half_field_deg: 27.4 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 11.33 to 86.37 mm at f/1.25 to 2.01, with a half field
of 27.4 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.3 behind surface 17, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 1.25 | 27.4 | 0.8000 | 31.7996 | 3.1004 | 8.25737 |
| 2 | 31.5 | not given | not given | 21.1648 | 8.5967 | 5.9385 | 8.187109 |
| 3 | 86.37 | 2.01 | 3.5 | 32.6200 | 2.5075 | 0.5725 | 8.155037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.674 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 48.86 | 8.75 | 1.713 / 53.9 | element 2 |
| 3 | -151.311 | 0.2 | air |  |
| 4 | 38.828 | 4.35 | 1.713 / 53.9 | element 3 |
| 5 | 82.199 | d5 | air |  |
| 6 | 43.485 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 14.546 | 5.4 | air |  |
| 8 | -18.923 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 18.923 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | -2509.856 | d10 | air |  |
| 11 | -22.894 | 0.75 | 1.7725 / 49.6 | element 7 |
| 12 | 149.356 | 1.75 | 1.84666 / 23.8 | element 8 |
| 13 | -149.356 | d13 | air |  |
| 14 | -150 | 3 | 1.58913 / 61.2 | element 9 |
| 15 | -38.988 | 0.2 | air |  |
| 16 | 2553.39 | 5.55 | 1.6968 / 55.5 | element 10 |
| 17 | -29.439 | 2.9 | air |  |
| 18 | 38.471 | 5.4 | 1.6968 / 55.5 | element 11 |
| 19 | -98.922 | 2.3 | air |  |
| 20 | -33.126 | 1 | 1.84666 / 23.8 | element 12 |
| 21 | 311.144 | 0.2 | air |  |
| 22 | 24.513 | 4.3 | 1.48749 / 70.2 | element 13 |
| 23 | 74.317 | 12.56 | air |  |
| 24 | 54.705 | 3.5 | 1.48749 / 70.2 | element 14 |
| 25 | -54.705 | 0.2 | air |  |
| 26 | 26.949 | 0.8 | 1.834 / 37.2 | element 15 |
| 27 | 11.749 | 2.54 | air |  |
| 28 | 14.263 | 6.4 | 1.51633 / 64.1 | element 16 |
| 29 | -74.465 | 5 | air |  |
| 30 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 31.5 | mm | 0.126 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 86.37 | mm | 0.345 | printed | lens table of Example 3 in text.md |
| bf_1 | back focal length, from the last surface | position 1 | 8.26 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 58.51 | mm | 0.468 | printed | lens table of Example 3 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.61 | mm | 0.117 | printed | lens table of Example 3 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -36.62 | mm | 0.293 | printed | lens table of Example 3 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 29.01 | mm | 0.232 | printed | lens table of Example 3 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 29 |  | 39.07 | mm | 0.313 | printed | lens table of Example 3 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 23 |  | 84.54 | mm | 0.676 | printed | lens table of Example 3 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 24 to 29 |  | 43.59 | mm | 0.349 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints a back focal length of 8.26 mm and the exit pupil -113.6 mm from the image.
