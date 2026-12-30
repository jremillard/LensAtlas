# Zoom lens, 10 elements, 28.647 to 54.512 mm, f/3.5

- lens: US4189212A/example-7
- source: US4189212A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.647 to 54.512
- f_number: 3.5
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 28.647 to 54.512 mm at f/3.5, with a half field of
37 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.647 | 3.5 | 37 | 36.742 | 40.722825 |
| 2 | 39.469 | 3.5 | not given | 17.469 | 49.439496 |
| 3 | 54.512 | 3.5 | not given | 3.389 | 61.557481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.6 | 3.8 | 1.76684 / 46.6 | element 1 |
| 2 | 30.519 | 9.4 | air |  |
| 3 | 3000 | 5.2 | 1.56732 / 42.8 | element 2 |
| 4 | -60.5 | 0.1 | air |  |
| 5 | -118.686 | 4.3 | 1.76684 / 46.6 | element 3 |
| 6 | 31.5 | 6.4 | air |  |
| 7 | 38.34 | 3.5 | 1.71736 / 29.5 | element 4 |
| 8 | 137.056 | d8 | air |  |
| 9 | 48.95 | 5.5 | 1.52 / 70.1 | element 5 |
| 10 | 2251.239 | 0.1 | air |  |
| 11 | 25.58 | 5.2 | 1.5168 / 64.2 | element 6 |
| 12 | 576.194 | 0.1 | air |  |
| 13 | 28.261 | 5 | 1.6172 / 54 | element 7 |
| 14 | 39.896 | 3.7 | air |  |
| 15 | -71.6 | 2.1 | 1.74 / 28.2 | element 8 |
| 16 | 20.344 | 2.5 | air |  |
| 17 | 170.7 | 3.7 | 1.5725 / 57.5 | element 9 |
| 18 | -32 | 0.1 | air |  |
| 19 | 97.717 | 2.3 | 1.62606 / 39.1 | element 10 |
| 20 | -1452.182 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.647 | mm | 0.115 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 39.469 | mm | 0.158 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 54.512 | mm | 0.218 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.724 | mm | 0.163 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.439 | mm | 0.198 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.556 | mm | 0.246 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
