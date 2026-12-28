# Zoom lens, 14 elements, 61.5 to 242.49 mm, f/4.1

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
- f_number: 4.1
- half_field_deg: 19.7 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 61.5 to 242.49 mm at f/4.1, with a half field of
19.7 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 4.1 | 19.7 | 16.94 | 31.43 | 10.91 | 65.971472 |
| 2 | 130 | 4.1 | 9.2 | 49.53 | 16.1 | 4.94 | 83.889551 |
| 3 | 242.49 | 4.1 | 5 | 71.4 | 2 | 2.77 | 93.396288 |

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
| 12 | infinity | 1 | air | stop in the patent, stop |
| 13 | 63.635 | 6 | 1.43875 / 95 | 12 in the patent, element 7 |
| 14 | -69.938 | 0.3 | air | 13 in the patent |
| 15 | 151.16 | 2.6 | 1.6968 / 55.5 | 14 in the patent, element 8 |
| 16 | -545.783 | 2.85 | air | 15 in the patent |
| 17 | -49.759 | 1.7 | 1.84666 / 23.8 | 16 in the patent, element 9 |
| 18 | -122.508 | d18 | air | 17 in the patent |
| 19 | 40.243 | 5.5 | 1.62299 / 58.2 | 18 in the patent, element 10 |
| 20 | 2719.651 | 10.8 | air | 19 in the patent |
| 21 | 235.429 | 1.6 | 1.60562 / 43.7 | 20 in the patent, element 11 |
| 22 | 34.36 | 3.08 | air | 21 in the patent |
| 23 | 1245.201 | 3.8 | 1.51633 / 64.1 | 22 in the patent, element 12 |
| 24 | -50.841 | 0.3 | air | 23 in the patent |
| 25 | 41.931 | 11 | 1.54814 / 45.8 | 24 in the patent, element 13 |
| 26 | -27.071 | 1.6 | 1.804 / 46.6 | 25 in the patent, element 14 |
| 27 | 159.811 | d27 | air | 26 in the patent, to the image |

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
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
