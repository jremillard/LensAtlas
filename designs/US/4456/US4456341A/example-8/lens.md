# Zoom lens, 13 elements, 71.27 to 149.72 mm, f/4

- lens: US4456341A/example-8
- source: US4456341A
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.27 to 149.72
- f_number: 4
- half_field_deg: 17.2 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 71.27 to 149.72 mm at f/4, with a half field of 17.2 to
8.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 71.27 | 4 | 17.2 | 2.16 | 25.58 | 35.937477 |
| 2 | 106.96 | 4 | not given | 21.53 | 14.39 | 35.945134 |
| 3 | 149.72 | 4 | 8.05 | 32.57 | 1 | 35.945204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.98 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 61.22 | 7.03 | 1.60311 / 60.7 | element 2 |
| 3 | -640.17 | 0.15 | air |  |
| 4 | 101.81 | 3.5 | 1.51633 / 64.1 | element 3 |
| 5 | 2429.94 | d5 | air |  |
| 6 | -230.5 | 1.5 | 1.72 / 50.2 | element 4 |
| 7 | 42.73 | 4.29 | air |  |
| 8 | -52.59 | 1.5 | 1.63854 / 55.4 | element 5 |
| 9 | 41.39 | 3.3 | 1.80518 / 25.4 | element 6 |
| 10 | -990.2 | d10 | air |  |
| 11 | 103.62 | 5.1 | 1.50137 / 56.4 | element 7 |
| 12 | -33.16 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -55.14 | 1.59 | air |  |
| 14 | 31.44 | 4 | 1.49831 / 65 | element 9 |
| 15 | 150.8 | 0.15 | air |  |
| 16 | 35.76 | 2.6 | 1.49831 / 65 | element 10 |
| 17 | 76.09 | 1.38 | air |  |
| 18 | 302.74 | 1.6 | 1.80518 / 25.4 | element 11 |
| 19 | 78.4 | 38.91 | air |  |
| 20 | -16.54 | 1.6 | 1.66672 / 48.3 | element 12 |
| 21 | -36.96 | 0.15 | air |  |
| 22 | 81.47 | 3.3 | 1.59551 / 39.2 | element 13 |
| 23 | -103.55 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.27 | mm | 0.285 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 106.96 | mm | 0.428 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 149.72 | mm | 0.599 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
