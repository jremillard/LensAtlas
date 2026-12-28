# Zoom lens, 15 elements, 25.034 to 380 mm, f/4 to 4.75

- lens: US10310241B2/table-49
- source: US10310241B2
- example: Table 49, TABLE-US-00049 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.034 to 380
- f_number: 4 to 4.75
- half_field_deg: 13.1 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 25.034 to 380 mm at f/4 to 4.75, with a half field
of 13.1 to 0.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 25.034 | 4 | 13.1 | 4.5 | 117.197 | 61.701 | 16.49919 |
| 2 | 100 | 4 | 3.1 | 114.035 | 16.314 | 53.049 | 16.499127 |
| 3 | 380 | 4.75 | 0.8 | 154.368 | 26.113 | 2.916 | 16.499622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.399 | 10.386 | 1.59522 / 67.73 | element 1 |
| 2 | 1728.931 | 0.2 | air |  |
| 3 | 367.501 | 2.65 | 1.788 / 47.37 | element 2 |
| 4 | 89.949 | 13.16 | 1.497 / 81.55 | element 3 |
| 5 | 627.536 | 0.2 | air |  |
| 6 | 131.406 | 8.105 | 1.43875 / 94.94 | element 4 |
| 7 | 327.171 | d7 | air |  |
| 8 | -214.076 | 2 | 1.83481 / 42.72 | element 5 |
| 9 | 90.051 | 1.231 | air |  |
| 10 | 100.764 | 5.606 | 1.84666 / 23.78 | element 6 |
| 11 | -485.371 | 2.209 | air |  |
| 12 | -248.972 | 2 | 1.58267 / 46.42 | element 7 |
| 13 | 126.794 | d13 | air |  |
| 14 | -103.184 | 1.2 | 1.6968 / 55.46 | element 8 |
| 15 | 23.318 | 3.29 | 1.85026 / 32.27 | element 9 |
| 16 | 52.303 | d16 | air |  |
| 17 | infinity | 1 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 46.542 | 4.834 | 1.59522 / 67.73 | element 10 |
| 21 | -58.878 | 1.964 | air |  |
| 22 | 45.58 | 5.202 | 1.43875 / 94.94 | element 11 |
| 23 | -35.837 | 1.8 | 1.8044 / 39.58 | element 12 |
| 24 | 268.315 | 40 | air |  |
| 25 | 26.755 | 1.8 | 1.883 / 40.76 | element 13 |
| 26 | 15.507 | 4.982 | 1.48749 / 70.24 | element 14 |
| 27 | 20.474 | 0.15 | air |  |
| 28 | 47.144 | 2.939 | 1.84666 / 23.78 | element 15 |
| 29 | 146.953 | 5 | air |  |
| 30 | infinity | 3.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.034 | mm | 0.1 | printed | TABLE-US-00049 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.5 | mm | 0.066 | printed | TABLE-US-00049 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.1 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00049 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00049 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.5 | mm | 0.066 | printed | TABLE-US-00049 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.1 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00049 or the text next to it |
| f_3 | focal length | position 3 | 380 | mm | 1.52 | printed | TABLE-US-00049 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.5 | mm | 0.19 | printed | TABLE-US-00049 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.8 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 5.3746): the printed height may be that of the image sensor,
  or a rounded field angle.
