# Zoom lens, 15 elements, 75.532 to 150 mm, f/4

- lens: US4350416A/embodiment-1
- source: US4350416A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 75.532 to 150
- f_number: 4
- half_field_deg: 16.4 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact zoom lens". It has 15
elements with spherical surfaces only. The focal length is 75.532 to 150 mm at f/4, with a half
field of 16.4 to 8 degrees. The table gives 3 positions.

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
| 1 | 75.532 | 4 | 16.4 | 3.794 | 21.482 | 6.161 | 39.87542 |
| 2 | 100.356 | 4 | not given | 14.294 | 14.459 | 2.685 | 39.87502 |
| 3 | 150 | 4 | 8 | 24.794 | 0.505 | 6.138 | 39.87463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.103 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 42.437 | 6 | 1.62299 / 58.2 | element 2 |
| 3 | 155.302 | 0.1 | air |  |
| 4 | 78.339 | 4.5 | 1.62299 / 58.2 | element 3 |
| 5 | -786.439 | d5 | air |  |
| 6 | -472.427 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -102.327 | 1.2 | air |  |
| 8 | -119.002 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 53.678 | 2.6 | air |  |
| 10 | -46.65 | 1 | 1.6968 / 55.5 | element 6 |
| 11 | 33.097 | 2.8 | 1.80518 / 25.4 | element 7 |
| 12 | 98.419 | d12 | air |  |
| 13 | 90.909 | 3.9 | 1.62299 / 58.2 | element 8 |
| 14 | -38.949 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -71.375 | d15 | air |  |
| 16 | 27.273 | 4 | 1.51112 / 60.5 | element 10 |
| 17 | 117.351 | 0.2 | air |  |
| 18 | 28.692 | 4 | 1.51112 / 60.5 | element 11 |
| 19 | 131.858 | 3.5 | air |  |
| 20 | 495.949 | 2 | 1.71735 / 29.5 | element 12 |
| 21 | 28.214 | 15.7 | air |  |
| 22 | 55.013 | 4 | 1.56732 / 42.8 | element 13 |
| 23 | -52.646 | 2.5 | air |  |
| 24 | -20.826 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | 154.757 | 3 | air |  |
| 26 | 73.842 | 4 | 1.59551 / 39.2 | element 15 |
| 27 | -62.938 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75.532 | mm | 0.302 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 100.356 | mm | 0.401 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The letters a to g between the numbers of the table name the lens groups; the variable spaces are
  those behind surfaces 5, 12 and 15.
- The table was read by an AI from the text of the patent and traced before it was taken.
