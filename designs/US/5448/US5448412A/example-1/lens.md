# Zoom lens, 15 elements, 80 to 200 mm, f/2.8

- lens: US5448412A/example-1
- source: US5448412A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 2.8
- half_field_deg: 15.6 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 15 elements with spherical surfaces only. The focal length is 80 to 200 mm at f/2.8, with a half
field of 15.6 to 6.1 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 2.8 | 15.6 | 1.82 | 35.37 | 18.02 | 45.279617 |
| 2 | 200 | 2.8 | 6.1 | 42.92 | 4.59 | 7.7 | 45.28228 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.08 | 10.8 | 1.48749 / 70.2 | element 1 |
| 2 | 284.463 | 0.8 | air |  |
| 3 | 74.951 | 3.8 | 1.72825 / 28.5 | element 2 |
| 4 | 57.834 | 26.63 | air |  |
| 5 | 107.346 | 9.16 | 1.72916 / 54.7 | element 3 |
| 6 | -253.662 | 3.3 | 1.80518 / 25.4 | element 4 |
| 7 | 1940.187 | d7 | air |  |
| 8 | -799.043 | 2 | 1.7725 / 49.6 | element 5 |
| 9 | 48.16 | 6.9 | air |  |
| 10 | -53.74 | 2 | 1.6968 / 55.5 | element 6 |
| 11 | 51.774 | 6 | 1.84666 / 23.9 | element 7 |
| 12 | -677.348 | d12 | air |  |
| 13 | 274.988 | 4.1 | 1.48749 / 70.2 | element 8 |
| 14 | -129.74 | 0.3 | air |  |
| 15 | 372.919 | 7.8 | 1.48749 / 70.2 | element 9 |
| 16 | -45.129 | 2.2 | 1.72047 / 34.7 | element 10 |
| 17 | -94.598 | d17 | air |  |
| 18 | 44.004 | 8.8 | 1.48749 / 70.2 | element 11 |
| 19 | -166.83 | 2.2 | 1.76182 / 26.5 | element 12 |
| 20 | 539.415 | 48.05 | air |  |
| 21 | 78.676 | 5 | 1.67 / 57.3 | element 13 |
| 22 | -210.321 | 5.29 | air |  |
| 23 | -38.285 | 2.1 | 1.7725 / 49.6 | element 14 |
| 24 | 60.867 | 0.2 | air |  |
| 25 | 55.728 | 6.54 | 1.804 / 46.6 | element 15 |
| 26 | -142.538 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.28 | mm | 0.181 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.28 | mm | 0.181 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
