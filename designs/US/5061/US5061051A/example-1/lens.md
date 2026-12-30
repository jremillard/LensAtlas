# Zoom lens, 15 elements, 11.34 to 86.31 mm, f/1.25 to 1.94

- lens: US5061051A/example-1
- source: US5061051A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.34 to 86.31
- f_number: 1.25 to 1.94
- half_field_deg: 27.3 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.34 to 86.31 mm at f/1.25 to 1.94, with a half field
of 27.3 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.7 behind surface 16, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 11.34 | 1.25 | 27.3 | 1.1800 | 30.0237 | 3.6964 | 8.278137 |
| 2 | 31.28 | not given | not given | 20.2392 | 8.7747 | 5.8862 | 8.21077 |
| 3 | 86.31 | 1.94 | 3.5 | 30.9600 | 3.0437 | 0.8964 | 8.126524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.272 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 48.294 | 8.5 | 1.6968 / 55.5 | element 2 |
| 3 | -241.338 | 0.2 | air |  |
| 4 | 40.997 | 5.2 | 1.713 / 53.9 | element 3 |
| 5 | 123.046 | d5 | air |  |
| 6 | 75.702 | 0.9 | 1.7725 / 49.6 | element 4 |
| 7 | 14.803 | 5.5 | air |  |
| 8 | -20.006 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 20.006 | 3.1 | 1.84666 / 23.8 | element 6 |
| 10 | -293.424 | d10 | air |  |
| 11 | -20.563 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -187.854 | d12 | air |  |
| 13 | -127.624 | 3.2 | 1.60311 / 60.7 | element 8 |
| 14 | -33.771 | 0.2 | air |  |
| 15 | 459.074 | 5.7 | 1.60311 / 60.7 | element 9 |
| 16 | -30.235 | 3.7 | air |  |
| 17 | 49.673 | 5.3 | 1.713 / 53.9 | element 10 |
| 18 | -74.095 | 2 | air |  |
| 19 | -35.05 | 1.2 | 1.84666 / 23.8 | element 11 |
| 20 | -352.5 | 0.2 | air |  |
| 21 | 26.427 | 4.1 | 1.51633 / 64.1 | element 12 |
| 22 | 81.849 | 13.93 | air |  |
| 23 | 57.744 | 3 | 1.48749 / 70.2 | element 13 |
| 24 | -70.704 | 0.2 | air |  |
| 25 | 24.596 | 1 | 1.834 / 37.2 | element 14 |
| 26 | 11.598 | 2.57 | air |  |
| 27 | 13.649 | 5.8 | 1.51633 / 64.1 | element 15 |
| 28 | -233.203 | 5 | air |  |
| 29 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.34 | mm | 0.0454 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 31.28 | mm | 0.125 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 86.31 | mm | 0.345 | printed | lens table of Example 1 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 55.96 | mm | 0.448 | printed | lens table of Example 1 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -14.11 | mm | 0.113 | printed | lens table of Example 1 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 12 |  | -33.22 | mm | 0.266 | printed | lens table of Example 1 in text.md |
| f_g4 | focal length, fourth group, surfaces 13 to 16 |  | 29.7 | mm | 0.238 | printed | lens table of Example 1 in text.md |
| f_g5 | focal length, fifth group, surfaces 17 to 28 |  | 37.59 | mm | 0.301 | printed | lens table of Example 1 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 17 to 22 |  | 61.94 | mm | 0.496 | printed | lens table of Example 1 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 23 to 28 |  | 50.04 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a back focal length of 8.26 mm (from the last surface of the table), a total
  length of 132.18 mm and the exit pupil -98.4 mm from the image.
