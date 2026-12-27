# Zoom lens, 16 elements, 61.5 to 242.83 mm

- lens: US7489452B2/table-3
- source: US7489452B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.5 to 242.83
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 61.5 to 242.83 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | not given | not given | 12.05 | 31.49 | 10.15 | 66.40706 |
| 2 | 130.01 | not given | not given | 49.67 | 17.78 | 4.4 | 81.570795 |
| 3 | 242.83 | not given | not given | 71.8 | 4.08 | 2.5 | 91.462989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.017 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 78.13 | 1.15 | air |  |
| 3 | 80.606 | 8.67 | 1.497 / 81.6 | element 2 |
| 4 | -428.92 | 1.83 | air |  |
| 5 | 103.09 | 4 | 1.48749 / 70.2 | element 3 |
| 6 | 199.34 | d6 | air |  |
| 7 | -206.316 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 33.981 | 5.45 | air |  |
| 9 | -52.755 | 1.7 | 1.816 / 46.6 | element 5 |
| 10 | 55.651 | 4.1 | 1.84666 / 23.8 | element 6 |
| 11 | -207.572 | 0.73 | air |  |
| 12 | 60.811 | 4 | 1.74 / 28.3 | element 7 |
| 13 | 250 | 1.8 | 1.816 / 46.6 | element 8 |
| 14 | 106.956 | d14 | air |  |
| 15 | 100.799 | 5 | 1.43875 / 95 | element 9 |
| 16 | -161.034 | 0.1 | air |  |
| 17 | 70.953 | 4.1 | 1.72916 / 54.7 | element 10 |
| 18 | -174.961 | 1.9 | air |  |
| 19 | -62.65 | 2.1 | 1.84666 / 23.8 | element 11 |
| 20 | -376.756 | d20 | air |  |
| 21 | 35.816 | 7.34 | 1.618 / 63.4 | element 12 |
| 22 | -303.628 | 4.28 | air |  |
| 23 | 238.542 | 5.37 | 1.7432 / 49.3 | element 13 |
| 24 | 31.339 | 4.06 | air |  |
| 25 | 335.096 | 3.44 | 1.60311 / 60.7 | element 14 |
| 26 | -63.603 | 0.3 | air |  |
| 27 | 42.818 | 11.1 | 1.54814 / 45.8 | element 15 |
| 28 | -22.593 | 1.5 | 1.804 / 46.6 | element 16 |
| 29 | 113.475 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.5 | mm | 0.246 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.39 | mm | 0.266 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 130.01 | mm | 0.52 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 81.55 | mm | 0.326 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 242.83 | mm | 0.971 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.43 | mm | 0.366 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
