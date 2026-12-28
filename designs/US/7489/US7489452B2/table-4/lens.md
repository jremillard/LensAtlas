# Zoom lens, 16 elements, 56.06 to 242.95 mm, f/4.1

- lens: US7489452B2/table-4
- source: US7489452B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.06 to 242.95
- f_number: 4.1
- half_field_deg: 21.5 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Telephoto zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 56.06 to 242.95 mm at f/4.1, with a half field of
21.5 to 5 degrees. The table gives 3 positions.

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
| 1 | 56.06 | 4.1 | 21.5 | 11.75 | 33.43 | 11.42 | 63.206387 |
| 2 | 129.59 | 4.1 | 9.3 | 49.39 | 16.69 | 4.09 | 83.540063 |
| 3 | 242.95 | 4.1 | 5 | 71.99 | 3 | 2.29 | 92.791234 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.459 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 77.795 | 1.14 | air |  |
| 3 | 80.096 | 8.62 | 1.497 / 81.6 | element 2 |
| 4 | -473.184 | 1.32 | air |  |
| 5 | 104.323 | 4 | 1.48749 / 70.2 | element 3 |
| 6 | 213.696 | d6 | air |  |
| 7 | -287.545 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 32.225 | 6.04 | air |  |
| 9 | -52.06 | 1.7 | 1.816 / 46.6 | element 5 |
| 10 | 56.68 | 4.23 | 1.84666 / 23.8 | element 6 |
| 11 | -205.225 | 0.88 | air |  |
| 12 | 59.79 | 4 | 1.74 / 28.3 | element 7 |
| 13 | 250 | 1.8 | 1.816 / 46.6 | element 8 |
| 14 | 106.312 | d14 | air |  |
| 15 | infinity | 1.07 | air | stop in the patent, stop |
| 16 | 105.461 | 5 | 1.43875 / 95 | 15 in the patent, element 9 |
| 17 | -160.044 | 0.86 | air | 16 in the patent |
| 18 | 68.76 | 4.1 | 1.72916 / 54.7 | 17 in the patent, element 10 |
| 19 | -224.336 | 2.22 | air | 18 in the patent |
| 20 | -65.114 | 2.1 | 1.84666 / 23.8 | 19 in the patent, element 11 |
| 21 | -517.391 | d21 | air | 20 in the patent |
| 22 | 36.087 | 7.43 | 1.618 / 63.4 | 21 in the patent, element 12 |
| 23 | -326.27 | 4.77 | air | 22 in the patent |
| 24 | 273.959 | 5.81 | 1.7432 / 49.3 | 23 in the patent, element 13 |
| 25 | 31.902 | 3.31 | air | 24 in the patent |
| 26 | 314.303 | 3.59 | 1.60311 / 60.7 | 25 in the patent, element 14 |
| 27 | -60.683 | 0.3 | air | 26 in the patent |
| 28 | 40.656 | 11.1 | 1.54814 / 45.8 | 27 in the patent, element 15 |
| 29 | -22.712 | 1.51 | 1.804 / 46.6 | 28 in the patent, element 16 |
| 30 | 107.946 | d30 | air | 29 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.06 | mm | 0.224 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 63.22 | mm | 0.253 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 129.59 | mm | 0.518 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.54 | mm | 0.334 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 242.95 | mm | 0.972 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.8 | mm | 0.371 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
