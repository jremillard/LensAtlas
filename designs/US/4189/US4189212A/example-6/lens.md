# Zoom lens, 13 elements, 25 to 47.766 mm, f/4

- lens: US4189212A/example-6
- source: US4189212A
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 47.766
- f_number: 4
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 25 to 47.766 mm at f/4, with a half field of 40.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d23 |
|---|---|---|---|---|---|
| 1 | 25 | 4 | 40.8 | 35.02 | 38.879299 |
| 2 | 34.461 | 4 | not given | 15.341 | 47.492031 |
| 3 | 47.766 | 4 | not given | 0.861 | 59.625126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.96 | 3.7 | 1.76684 / 46.6 | element 1 |
| 2 | 31.585 | 9.3 | air |  |
| 3 | -1100 | 4.8 | 1.50137 / 56.5 | element 2 |
| 4 | -67.23 | 0.1 | air |  |
| 5 | -190.332 | 2.1 | 1.80985 / 22.9 | element 3 |
| 6 | -89 | 1 | 1.76684 / 46.6 | element 4 |
| 7 | 36.661 | 18.5 | air |  |
| 8 | 56.6 | 3.5 | 1.74 / 28.2 | element 5 |
| 9 | 113.765 | d9 | air |  |
| 10 | 56 | 3.5 | 1.53172 / 48.9 | element 6 |
| 11 | -121 | 1.5 | 1.80518 / 25.5 | element 7 |
| 12 | -275.395 | 0.1 | air |  |
| 13 | 31.2 | 3.9 | 1.50137 / 56.5 | element 8 |
| 14 | 220 | 0.1 | air |  |
| 15 | 21.365 | 6.7 | 1.50137 / 56.5 | element 9 |
| 16 | 79.163 | 3.75 | air |  |
| 17 | -554 | 2.4 | 1.80518 / 25.5 | element 10 |
| 18 | 16.7 | 1.9 | air |  |
| 19 | 350 | 1.1 | 1.6968 / 55.6 | element 11 |
| 20 | 87.133 | 2.5 | 1.50137 / 56.5 | element 12 |
| 21 | -54.953 | 0.1 | air |  |
| 22 | 167.188 | 2.1 | 1.59551 / 39.2 | element 13 |
| 23 | -62.039 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 34.461 | mm | 0.138 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 47.766 | mm | 0.191 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.828 | mm | 0.155 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.392 | mm | 0.19 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.437 | mm | 0.238 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
