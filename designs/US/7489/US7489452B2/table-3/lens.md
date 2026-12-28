# Zoom lens, 16 elements, 61.5 to 242.83 mm, f/4.1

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
- f_number: 4.1
- half_field_deg: 19.8 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 61.5 to 242.83 mm at f/4.1, with a half field of
19.8 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 61.5 | 4.1 | 19.8 | 12.05 | 30.41 | 10.15 | 66.40706 |
| 2 | 130.01 | 4.1 | 9.2 | 49.67 | 16.7 | 4.4 | 81.570795 |
| 3 | 242.83 | 4.1 | 5 | 71.8 | 3 | 2.5 | 91.462989 |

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
| 15 | infinity | 1.08 | air | stop in the patent, stop |
| 16 | 100.799 | 5 | 1.43875 / 95 | 15 in the patent, element 9 |
| 17 | -161.034 | 0.1 | air | 16 in the patent |
| 18 | 70.953 | 4.1 | 1.72916 / 54.7 | 17 in the patent, element 10 |
| 19 | -174.961 | 1.9 | air | 18 in the patent |
| 20 | -62.65 | 2.1 | 1.84666 / 23.8 | 19 in the patent, element 11 |
| 21 | -376.756 | d21 | air | 20 in the patent |
| 22 | 35.816 | 7.34 | 1.618 / 63.4 | 21 in the patent, element 12 |
| 23 | -303.628 | 4.28 | air | 22 in the patent |
| 24 | 238.542 | 5.37 | 1.7432 / 49.3 | 23 in the patent, element 13 |
| 25 | 31.339 | 4.06 | air | 24 in the patent |
| 26 | 335.096 | 3.44 | 1.60311 / 60.7 | 25 in the patent, element 14 |
| 27 | -63.603 | 0.3 | air | 26 in the patent |
| 28 | 42.818 | 11.1 | 1.54814 / 45.8 | 27 in the patent, element 15 |
| 29 | -22.593 | 1.5 | 1.804 / 46.6 | 28 in the patent, element 16 |
| 30 | 113.475 | d30 | air | 29 in the patent, to the image |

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
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
