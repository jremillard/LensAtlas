# Zoom lens, 14 elements, 82.4 to 156 mm, f/4.6

- lens: US9213173B2/table-1
- source: US9213173B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 156
- f_number: 4.6
- half_field_deg: 18.7 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 82.4 to 156 mm at f/4.6, with a half field of 18.7
to 10 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | 18.7 | 74.07 | 5 | 39.42 | 86.574868 |
| 2 | 105 | 4.6 | 14.7 | 42.79 | 11.98 | 32.45 | 93.542918 |
| 3 | 156 | 4.6 | 10 | 7.08 | 27.26 | 17.16 | 108.849105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.459 | 2.5 | 1.72916 / 54.7 | element 1 |
| 2 | 45.551 | 9.77 | air |  |
| 3 | -397.295 | 2.5 | 1.62041 / 60.3 | element 2 |
| 4 | 183.591 | 1 | air |  |
| 5 | 59.958 | 5.88 | 1.80518 / 25.4 | element 3 |
| 6 | 93.562 | d6 | air |  |
| 7 | -1631.149 | 6 | 1.8042 / 46.5 | element 4 |
| 8 | -53.043 | 2 | 1.80518 / 25.5 | element 5 |
| 9 | -126.748 | 0.1 | air |  |
| 10 | 67.633 | 4.1 | 1.72916 / 54.7 | element 6 |
| 11 | 218.797 | 3.04 | air |  |
| 12 | 70.331 | 2 | 1.51742 / 52.4 | element 7 |
| 13 | 21.848 | 11.3 | 1.497 / 81.6 | element 8 |
| 14 | 74.206 | d14 | air |  |
| 15 | infinity | 2.4 | air | stop |
| 16 | -91.789 | 4.4 | 1.8061 / 40.9 | element 9 |
| 17 | -41.761 | 2 | 1.60311 / 60.7 | element 10 |
| 18 | 58.975 | 1.5 | air |  |
| 19 | 58.201 | 4 | 1.69895 / 30.1 | element 11 |
| 20 | 85.851 | d20 | air |  |
| 21 | -103.96 | 4.7 | 1.497 / 81.6 | element 12 |
| 22 | -50.226 | 0.1 | air |  |
| 23 | 103.369 | 6 | 1.48749 / 70.4 | element 13 |
| 24 | -65.913 | 0.8 | air |  |
| 25 | -54.24 | 2 | 1.8044 / 39.6 | element 14 |
| 26 | -154.466 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 86.58 | mm | 0.346 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.7 deg, position 1 | 27.75 | mm | 0.555 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 93.56 | mm | 0.374 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.7 deg, position 2 | 27.75 | mm | 0.555 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 156 | mm | 0.624 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 108.84 | mm | 0.435 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0 deg, position 3 | 27.75 | mm | 0.555 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
