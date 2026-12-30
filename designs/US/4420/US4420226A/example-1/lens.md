# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-1
- source: US4420226A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 5.4421 | 37.8445 | 26.7174 | 80.460445 |
| 2 | 200 | 5.6 | not given | 46.6792 | 19.1428 | 4.182 | 80.460568 |
| 3 | 300 | 5.6 | not given | 60.4249 | 0.4412 | 9.1379 | 80.460438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.16742 | 2.94551 | 1.80518 / 25.4 | element 1 |
| 2 | 78.67826 | 6.87285 | 1.58913 / 61.1 | element 2 |
| 3 | 2853.54186 | 0.19637 | air |  |
| 4 | 110.4711 | 4.90918 | 1.51633 / 64.1 | element 3 |
| 5 | 59522.0827 | d5 | air |  |
| 6 | -630.23264 | 1.47275 | 1.6968 / 55.5 | element 4 |
| 7 | 49.94571 | 3.16932 | air |  |
| 8 | -54.81991 | 1.47275 | 1.6968 / 55.5 | element 5 |
| 9 | 46.44924 | 3.52589 | 1.80518 / 25.4 | element 6 |
| 10 | -2089.27067 | d10 | air |  |
| 11 | 126.42425 | 5.36975 | 1.53172 / 48.9 | element 7 |
| 12 | -33.20077 | 2.35641 | 1.80518 / 25.4 | element 8 |
| 13 | -59.1878 | d13 | air |  |
| 14 | 34.7053 | 3.92734 | 1.61375 / 56.4 | element 9 |
| 15 | 80.51276 | 0.98184 | air |  |
| 16 | 57.98799 | 2.45459 | 1.80518 / 25.4 | element 10 |
| 17 | 28.40067 | 3.88796 | 1.5927 / 35.3 | element 11 |
| 18 | 68.6181 | 32.91106 | air |  |
| 19 | 143.2858 | 3.43643 | 1.60311 / 60.7 | element 12 |
| 20 | -117.87205 | 3.43434 | air |  |
| 21 | -28.89701 | 1.47275 | 1.7725 / 46.6 | element 13 |
| 22 | 227.15648 | 3.7832 | 1.64769 / 33.8 | element 14 |
| 23 | -59.28424 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
