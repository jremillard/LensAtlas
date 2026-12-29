# Zoom lens, 14 elements, 61.5 to 175.5 mm

- lens: US4592626A/embodiment-1
- source: US4592626A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 175.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 61.5 to 175.5 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d24 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | not given | not given | 4.091 | 34.895 | 5.43 | 54.388876 |
| 2 | 103.9 | not given | not given | 28.48 | 20.671 | 8.158 | 54.38588 |
| 3 | 175.5 | not given | not given | 38.591 | 0.654 | 18.064 | 54.373624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.48 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 65.71 | 1.2 | air |  |
| 3 | 59.88 | 7.5 | 1.47069 / 67.4 | element 2 |
| 4 | -483.33 | 0.15 | air |  |
| 5 | 61.68 | 5.2 | 1.51633 / 64.2 | element 3 |
| 6 | 118.86 | d6 | air |  |
| 7 | -1825.47 | 3.8 | 1.617 / 62.8 | element 4 |
| 8 | -70.26 | 0.12 | air |  |
| 9 | 255.67 | 1.48 | 1.7725 / 49.7 | element 5 |
| 10 | 35.46 | 5.2 | air |  |
| 11 | -26.29 | 1.48 | 1.7859 / 44.2 | element 6 |
| 12 | 49.78 | 1.4 | air |  |
| 13 | 61.75 | 4.6 | 1.80518 / 25.4 | element 7 |
| 14 | -72.01 | d14 | air |  |
| 15 | 146.01 | 3.5 | 1.48749 / 70.2 | element 8 |
| 16 | -93.72 | 0.12 | air |  |
| 17 | 53.04 | 4.4 | 1.48749 / 70.2 | element 9 |
| 18 | -2191.73 | 0.12 | air |  |
| 19 | 23.72 | 5.45 | 1.48749 / 70.2 | element 10 |
| 20 | 52.78 | 5.2 | air |  |
| 21 | 127.72 | 1.8 | 1.80518 / 25.4 | element 11 |
| 22 | 23.39 | 2.2 | air |  |
| 23 | 51.19 | 4.5 | 1.64769 / 33.8 | element 12 |
| 24 | -79.16 | d24 | air |  |
| 25 | 210.61 | 4 | 1.65128 / 38.3 | element 13 |
| 26 | 257.53 | 4.5 | air |  |
| 27 | -35.09 | 2 | 1.7859 / 44.2 | element 14 |
| 28 | -56.42 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.4 | mm | 0.218 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 103.9 | mm | 0.416 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.4 | mm | 0.218 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 175.5 | mm | 0.702 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.4 | mm | 0.218 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
