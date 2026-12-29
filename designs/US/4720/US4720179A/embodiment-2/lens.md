# Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 6.7

- lens: US4720179A/embodiment-2
- source: US4720179A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.5 to 6.7
- half_field_deg: 30.85 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements with spherical surfaces only. The focal length is 36 to 68 mm at
f/3.5 to 6.7, with a half field of 30.85 to 17.8 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 30.85 | 11.05 | 9.997807 |
| 2 | 68 | 6.7 | 17.8 | 3.388 | 41.139031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.002 | 1.963 | 1.6968 / 55.5 | element 1 |
| 2 | 44.778 | 1.899 | air |  |
| 3 | -23.164 | 1.3 | 1.83481 / 42.7 | element 2 |
| 4 | -2384.334 | 1.259 | air |  |
| 5 | -90.174 | 6 | 1.744 / 44.7 | element 3 |
| 6 | -29.728 | 2.124 | air |  |
| 7 | 28.961 | 3.928 | 1.58267 / 46.3 | element 4 |
| 8 | -10.344 | 2.244 | 1.80518 / 25.4 | element 5 |
| 9 | -19.955 | d9 | air |  |
| 10 | -37.145 | 2.972 | 1.80518 / 25.4 | element 6 |
| 11 | -15.613 | 1.631 | air |  |
| 12 | -14.904 | 1.5 | 1.834 / 37.2 | element 7 |
| 13 | -34.696 | 2.369 | air |  |
| 14 | -14.343 | 1.5 | 1.834 / 37.2 | element 8 |
| 15 | -56.214 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.2 | mm | 0.165 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
