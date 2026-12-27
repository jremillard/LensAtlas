# Zoom lens, 14 elements, 61.5 to 242.49 mm

- lens: US7489452B2/table-5
- source: US7489452B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 242.49
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 61.5 to 242.49 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | not given | not given | 16.94 | 32.43 | 10.91 | 65.971472 |
| 2 | 130 | not given | not given | 49.53 | 17.1 | 4.94 | 83.889551 |
| 3 | 242.49 | not given | not given | 71.4 | 3 | 2.77 | 93.396288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.381 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 75.878 | 2 | air |  |
| 3 | 87.014 | 8.8 | 1.497 / 81.6 | element 2 |
| 4 | -239.344 | 0.72 | air |  |
| 5 | 65.866 | 4 | 1.48749 / 70.2 | element 3 |
| 6 | 84.802 | d6 | air |  |
| 7 | -5332.62 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 36.109 | 6.1 | air |  |
| 9 | -35.745 | 1.8 | 1.63854 / 55.4 | element 5 |
| 10 | 49.217 | 4.1 | 1.84666 / 23.8 | element 6 |
| 11 | -234.004 | d11 | air |  |
| 12 | 63.635 | 6 | 1.43875 / 95 | element 7 |
| 13 | -69.938 | 0.3 | air |  |
| 14 | 151.16 | 2.6 | 1.6968 / 55.5 | element 8 |
| 15 | -545.783 | 2.85 | air |  |
| 16 | -49.759 | 1.7 | 1.84666 / 23.8 | element 9 |
| 17 | -122.508 | d17 | air |  |
| 18 | 40.243 | 5.5 | 1.62299 / 58.2 | element 10 |
| 19 | 2719.651 | 10.8 | air |  |
| 20 | 235.429 | 1.6 | 1.60562 / 43.7 | element 11 |
| 21 | 34.36 | 3.08 | air |  |
| 22 | 1245.201 | 3.8 | 1.51633 / 64.1 | element 12 |
| 23 | -50.841 | 0.3 | air |  |
| 24 | 41.931 | 11 | 1.54814 / 45.8 | element 13 |
| 25 | -27.071 | 1.6 | 1.804 / 46.6 | element 14 |
| 26 | 159.811 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.97 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.89 | mm | 0.336 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 242.49 | mm | 0.97 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 93.4 | mm | 0.374 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
