# Zoom lens, 15 elements, 72.221 to 146.5 mm, f/4

- lens: US4350416A/embodiment-3
- source: US4350416A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.221 to 146.5
- f_number: 4
- half_field_deg: 17.2 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact zoom lens". It has 15
elements with spherical surfaces only. The focal length is 72.221 to 146.5 mm at f/4, with a half
field of 17.2 to 8.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 72.221 | 4 | 17.2 | 3.055 | 21.968 | 6.31 | 38.21349 |
| 2 | 97.824 | 4 | not given | 14.275 | 14.466 | 2.592 | 38.2164 |
| 3 | 146.5 | 4 | 8.1 | 24.715 | 0.3 | 6.318 | 38.22285 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.376 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 40.25 | 6.2 | 1.62299 / 58.2 | element 2 |
| 3 | 217.791 | 0.1 | air |  |
| 4 | 101.646 | 3.52 | 1.62299 / 58.2 | element 3 |
| 5 | -1360.521 | d5 | air |  |
| 6 | -290.812 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -108.018 | 2.01 | air |  |
| 8 | -164.525 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 54.256 | 2.45 | air |  |
| 10 | -44.956 | 1 | 1.6968 / 55.5 | element 6 |
| 11 | 32.841 | 2.55 | 1.80518 / 25.4 | element 7 |
| 12 | 100.338 | d12 | air |  |
| 13 | 90.734 | 3.65 | 1.62299 / 58.2 | element 8 |
| 14 | -40.123 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -72.381 | d15 | air |  |
| 16 | 24.136 | 3.87 | 1.51112 / 60.5 | element 10 |
| 17 | 107.365 | 0.15 | air |  |
| 18 | 28.823 | 3 | 1.51112 / 60.5 | element 11 |
| 19 | 115.031 | 4 | air |  |
| 20 | infinity | 1.9 | 1.71736 / 29.5 | element 12 |
| 21 | 28.17 | 15 | air |  |
| 22 | 52.379 | 3.8 | 1.56732 / 42.8 | element 13 |
| 23 | -52.379 | 2.4 | air |  |
| 24 | -19.037 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 230.64 | 2.4 | air |  |
| 26 | 73.097 | 4.5 | 1.59551 / 39.2 | element 15 |
| 27 | -55.397 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.221 | mm | 0.289 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 97.824 | mm | 0.391 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 146.5 | mm | 0.586 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The letters a to g between the numbers of the table name the lens groups; the variable spaces are
  those behind surfaces 5, 12 and 15.
- The half field of the long end is 8.1 degrees; the text prints 16.2 degrees for the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
