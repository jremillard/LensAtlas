# Zoom lens, 15 elements, 72.215 to 146.5 mm, f/4

- lens: US4350416A/embodiment-2
- source: US4350416A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.215 to 146.5
- f_number: 4
- half_field_deg: 17.2 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact zoom lens". It has 15
elements with spherical surfaces only. The focal length is 72.215 to 146.5 mm at f/4, with a half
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
| 1 | 72.215 | 4 | 17.2 | 3.03 | 21.948 | 6.18 | 38.53549 |
| 2 | 96.624 | 4 | not given | 13.83 | 14.775 | 2.552 | 38.53572 |
| 3 | 146.5 | 4 | 8.1 | 24.63 | 0.218 | 6.31 | 38.53499 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.228 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 39.623 | 6 | 1.62299 / 58.2 | element 2 |
| 3 | 203.048 | 0.1 | air |  |
| 4 | 101.015 | 3.5 | 1.62299 / 58.2 | element 3 |
| 5 | -1280.761 | d5 | air |  |
| 6 | -348.604 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -111.046 | 2 | air |  |
| 8 | -160.931 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 53.766 | 2.5 | air |  |
| 10 | -44.851 | 1 | 1.6968 / 55.5 | element 6 |
| 11 | 32.489 | 2.5 | 1.80518 / 25.4 | element 7 |
| 12 | 99.412 | d12 | air |  |
| 13 | 93.728 | 3.5 | 1.62299 / 58.2 | element 8 |
| 14 | -39.182 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -70.341 | d15 | air |  |
| 16 | 22.869 | 3.8 | 1.51112 / 60.5 | element 10 |
| 17 | 107.93 | 0.2 | air |  |
| 18 | 30.775 | 3.8 | 1.51112 / 60.5 | element 11 |
| 19 | 155.311 | 3.4 | air |  |
| 20 | -282.485 | 1.9 | 1.71736 / 29.5 | element 12 |
| 21 | 29.142 | 15 | air |  |
| 22 | 51.265 | 3.8 | 1.54072 / 47.2 | element 13 |
| 23 | -51.175 | 2.4 | air |  |
| 24 | -17.964 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 279.981 | 1 | air |  |
| 26 | 69.907 | 4 | 1.5927 / 35.3 | element 15 |
| 27 | -47.295 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.215 | mm | 0.289 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 96.624 | mm | 0.386 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 146.5 | mm | 0.586 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The letters a to g between the numbers of the table name the lens groups; the variable spaces are
  those behind surfaces 5, 12 and 15.
- The half field of the long end is 8.1 degrees; the text prints 16.2 degrees for the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
