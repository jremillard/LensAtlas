# Zoom lens, 15 elements, 61.5 to 242.22 mm, f/4.1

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
- f_number: 4.1
- half_field_deg: 19.8 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 61.5 to 242.22 mm at f/4.1, with a half field of
19.8 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 4.1 | 19.8 | 7.79 | 33.69 | 10.62 | 67.505393 |
| 2 | 129.98 | 4.1 | 9.2 | 51.82 | 18.65 | 4.5 | 80.681672 |
| 3 | 242.22 | 4.1 | 5 | 76.3 | 2.92 | 2.69 | 89.218695 |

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
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 82.5 | 5.6 | 1.43875 / 95 | 14 in the patent, element 8 |
| 16 | -105.19 | 0.2 | air | 15 in the patent |
| 17 | 75.438 | 4.4 | 1.72916 / 54.7 | 16 in the patent, element 9 |
| 18 | -1693.408 | 2.2 | air | 17 in the patent |
| 19 | -70.01 | 2.1 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | -360 | d20 | air | 19 in the patent |
| 21 | 35.636 | 7.3 | 1.618 / 63.4 | 20 in the patent, element 11 |
| 22 | -564.33 | 6.17 | air | 21 in the patent |
| 23 | 483.314 | 3.2 | 1.7432 / 49.3 | 22 in the patent, element 12 |
| 24 | 31.92 | 3.7 | air | 23 in the patent |
| 25 | 666.343 | 4.2 | 1.60311 / 60.7 | 24 in the patent, element 13 |
| 26 | -55.409 | 0.3 | air | 25 in the patent |
| 27 | 41 | 11 | 1.53172 / 48.9 | 26 in the patent, element 14 |
| 28 | -24.213 | 1.6 | 1.7725 / 49.6 | 27 in the patent, element 15 |
| 29 | 103.398 | d29 | air | 28 in the patent, to the image |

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
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
