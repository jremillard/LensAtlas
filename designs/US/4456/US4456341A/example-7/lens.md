# Zoom lens, 13 elements, 71 to 149.16 mm, f/4

- lens: US4456341A/example-7
- source: US4456341A
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71 to 149.16
- f_number: 4
- half_field_deg: 17.2 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 71 to 149.16 mm at f/4, with a half field of 17.2 to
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 71 | 4 | 17.2 | 1.51 | 26.19 | 11.27 | 42.86997 |
| 2 | 106.56 | 4 | not given | 20.73 | 15.15 | 3.09 | 42.871495 |
| 3 | 149.16 | 4 | 8.05 | 31.84 | 1.75 | 5.38 | 42.88115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.25 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 48.51 | 7.03 | 1.60311 / 60.7 | element 2 |
| 3 | 3483.41 | 0.15 | air |  |
| 4 | 123.65 | 3.5 | 1.51633 / 64.1 | element 3 |
| 5 | 2492.65 | d5 | air |  |
| 6 | -129.96 | 1.5 | 1.72 / 50.2 | element 4 |
| 7 | 45.85 | 2.7 | air |  |
| 8 | -53.47 | 1.5 | 1.63854 / 55.4 | element 5 |
| 9 | 39.32 | 3.3 | 1.80518 / 25.4 | element 6 |
| 10 | -580.02 | d10 | air |  |
| 11 | 113.26 | 5.1 | 1.50137 / 56.4 | element 7 |
| 12 | -29.21 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -49.62 | d13 | air |  |
| 14 | 33.94 | 4 | 1.48749 / 70.1 | element 9 |
| 15 | 115.37 | 0.15 | air |  |
| 16 | 41.25 | 2.6 | 1.48749 / 70.1 | element 10 |
| 17 | 70.98 | 0.74 | air |  |
| 18 | 191.63 | 1.6 | 1.80518 / 25.4 | element 11 |
| 19 | 90.32 | 20.86 | air |  |
| 20 | 105.08 | 3.3 | 1.51118 / 51 | element 12 |
| 21 | -127.65 | 13.73 | air |  |
| 22 | -20.8 | 2 | 1.63854 / 55.4 | element 13 |
| 23 | -44.53 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71 | mm | 0.284 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 106.56 | mm | 0.426 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 149.16 | mm | 0.597 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
