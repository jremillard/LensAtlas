# Zoom lens, 10 elements, 36 to 68.5 mm, f/4

- lens: US4726667A/example-8
- source: US4726667A
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.5
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Focusing method in optical lens
system with variable focal length". It has 10 elements with spherical surfaces only. The focal
length is 36 to 68.5 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4 | not given | 46.17 | 4.97 | 39.001439 |
| 2 | 50 | 4 | not given | 20.52 | 12.71 | 39.00804 |
| 3 | 68.5 | 4 | not given | 2.71 | 22.95 | 38.999419 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.778 | 1.98 | 1.834 / 37.2 | element 1 |
| 2 | 29.536 | 5.08 | air |  |
| 3 | 110.085 | 1.88 | 1.834 / 37.2 | element 2 |
| 4 | 38.475 | 3.14 | air |  |
| 5 | 36.39 | 5.96 | 1.80518 / 25.4 | element 3 |
| 6 | 146.041 | d6 | air |  |
| 7 | 83.524 | 4.07 | 1.7432 / 49.3 | element 4 |
| 8 | -36.472 | 1.38 | 1.84666 / 23.9 | element 5 |
| 9 | -65.555 | 0.1 | air |  |
| 10 | 27.042 | 3.33 | 1.7725 / 49.6 | element 6 |
| 11 | 65.989 | 3.89 | air |  |
| 12 | -89.535 | 8.05 | 1.60311 / 60.7 | element 7 |
| 13 | -545.583 | 1.1 | 1.7552 / 27.5 | element 8 |
| 14 | 23.282 | 4.5 | air |  |
| 15 | 301.296 | 4.43 | 1.58267 / 46.4 | element 9 |
| 16 | -27.87 | d16 | air |  |
| 17 | -225.392 | 1.6 | 1.53172 / 48.9 | element 10 |
| 18 | 481.879 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
