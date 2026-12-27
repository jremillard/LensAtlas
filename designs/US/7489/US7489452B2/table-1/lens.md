# Zoom lens, 15 elements, 61.5 to 242.22 mm

- lens: US7489452B2/table-1
- source: US7489452B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 242.22
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 61.5 to 242.22 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | not given | not given | 7.79 | 34.69 | 10.62 | 67.505393 |
| 2 | 129.98 | not given | not given | 51.82 | 19.65 | 4.5 | 80.681672 |
| 3 | 242.22 | not given | not given | 76.3 | 3.92 | 2.69 | 89.218695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.65 | 2.6 | 1.84666 / 23.8 | element 1 |
| 2 | 80.388 | 1.95 | air |  |
| 3 | 83.914 | 8.8 | 1.497 / 81.6 | element 2 |
| 4 | -435.054 | 0.3 | air |  |
| 5 | 106.3 | 4.7 | 1.48749 / 70.2 | element 3 |
| 6 | 180.812 | d6 | air |  |
| 7 | -288.152 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 34.871 | 5.4 | air |  |
| 9 | -49.4 | 1.8 | 1.804 / 46.6 | element 5 |
| 10 | 67.227 | 4.6 | 1.84666 / 23.8 | element 6 |
| 11 | -142.289 | 0.5 | air |  |
| 12 | 63 | 3.4 | 1.80518 / 25.4 | element 7 |
| 13 | 97.81 | d13 | air |  |
| 14 | 82.5 | 5.6 | 1.43875 / 95 | element 8 |
| 15 | -105.19 | 0.2 | air |  |
| 16 | 75.438 | 4.4 | 1.72916 / 54.7 | element 9 |
| 17 | -1693.408 | 2.2 | air |  |
| 18 | -70.01 | 2.1 | 1.84666 / 23.8 | element 10 |
| 19 | -360 | d19 | air |  |
| 20 | 35.636 | 7.3 | 1.618 / 63.4 | element 11 |
| 21 | -564.33 | 6.17 | air |  |
| 22 | 483.314 | 3.2 | 1.7432 / 49.3 | element 12 |
| 23 | 31.92 | 3.7 | air |  |
| 24 | 666.343 | 4.2 | 1.60311 / 60.7 | element 13 |
| 25 | -55.409 | 0.3 | air |  |
| 26 | 41 | 11 | 1.53172 / 48.9 | element 14 |
| 27 | -24.213 | 1.6 | 1.7725 / 49.6 | element 15 |
| 28 | 103.398 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.5 | mm | 0.27 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 129.98 | mm | 0.52 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 80.69 | mm | 0.323 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 242.22 | mm | 0.969 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.21 | mm | 0.357 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
