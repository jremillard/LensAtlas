# Zoom lens, 8 elements, 39 to 84.99 mm, f/3.4 to 7.4

- lens: US4984877A/example-1
- source: US4984877A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 84.99
- f_number: 3.4 to 7.4
- half_field_deg: 28.6 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaishi from the patent "High zoom-ratio/zoom lens system
for use in a compact camera". It has 8 elements with spherical surfaces only. The focal length is 39
to 84.99 mm at f/3.4 to 7.4, with a half field of 28.6 to 14.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.4 | 28.6 | 4.1 | 11.75 | 9.956816 |
| 2 | 55.04 | 4.8 | 21.4 | 4.37 | 6.99 | 24.090634 |
| 3 | 84.99 | 7.4 | 14.3 | 4.05 | 2.9 | 50.579915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.04 | 2.23 | 1.51823 / 59 | element 1 |
| 2 | 54.782 | 1.99 | air |  |
| 3 | -21.093 | 1.1 | 1.834 / 37.2 | element 2 |
| 4 | -332.395 | 0.35 | air |  |
| 5 | -63.884 | 6.8 | 1.71736 / 29.5 | element 3 |
| 6 | -21.866 | d6 | air |  |
| 7 | 25.575 | 4.56 | 1.48749 / 70.2 | element 4 |
| 8 | -12.175 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -20.758 | d9 | air |  |
| 10 | -58.599 | 3.01 | 1.80518 / 25.4 | element 6 |
| 11 | -18.7 | 1.31 | air |  |
| 12 | -21.404 | 1.3 | 1.834 / 37.2 | element 7 |
| 13 | -98.845 | 3.62 | air |  |
| 14 | -13.191 | 1.4 | 1.7725 / 49.6 | element 8 |
| 15 | -51.714 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.97 | mm | 0.0399 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 55.04 | mm | 0.22 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.12 | mm | 0.0965 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 84.99 | mm | 0.34 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.7 | mm | 0.203 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
