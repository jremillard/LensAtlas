# Zoom lens, 12 elements, 103 to 289.79 mm, f/4.6 to 5.7

- lens: US5347399A/example-4
- source: US5347399A
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 289.79
- f_number: 4.6 to 5.7
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103 to 289.79 mm at f/4.6 to 5.7, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.8 | 3 | 45.13 | 44.72 | 50.47232 |
| 2 | 210 | 5.2 | 5.8 | 17.96 | 18.44 | 45.75 | 61.130429 |
| 3 | 289.79 | 5.7 | 4.2 | 21.58 | 4.5 | 46.14 | 71.092036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.196 | 7.84 | 1.51633 / 64.1 | element 1 |
| 2 | -185.956 | 0.2 | air |  |
| 3 | 87.664 | 7.57 | 1.48749 / 70.2 | element 2 |
| 4 | -138.657 | 2 | 1.80518 / 25.4 | element 3 |
| 5 | 620.418 | d5 | air |  |
| 6 | 284.917 | 5.64 | 1.80518 / 25.4 | element 4 |
| 7 | -43.889 | 1.5 | 1.6968 / 55.5 | element 5 |
| 8 | 47.88 | 4.88 | air |  |
| 9 | -45.106 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 203.517 | d10 | air |  |
| 11 | 60.579 | 5.07 | 1.60311 / 60.7 | element 7 |
| 12 | -124.527 | 0.2 | air |  |
| 13 | 43.029 | 6.37 | 1.48749 / 70.2 | element 8 |
| 14 | -73.674 | 2.1 | 1.80518 / 25.4 | element 9 |
| 15 | 280.501 | d15 | air |  |
| 16 | 43.422 | 3.15 | 1.56732 / 42.8 | element 10 |
| 17 | -867.177 | 1.61 | air |  |
| 18 | -36.61 | 1.5 | 1.834 / 37.2 | element 11 |
| 19 | 24.326 | 5.11 | 1.80518 / 25.4 | element 12 |
| 20 | -1355.819 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.48 | mm | 0.202 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 210 | mm | 0.84 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.17 | mm | 0.245 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 289.79 | mm | 1.16 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.09 | mm | 0.284 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
