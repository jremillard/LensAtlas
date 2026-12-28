# Zoom lens, 14 elements, 82.4 to 156 mm, f/4.6

- lens: US9213173B2/table-10
- source: US9213173B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 156
- f_number: 4.6
- half_field_deg: 18.8 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 82.4 to 156 mm at f/4.6, with a half field of 18.8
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | 18.8 | 71.75 | 5 | 32.88 | 94.924764 |
| 2 | 105 | 4.6 | 14.8 | 41.64 | 9.72 | 28.16 | 99.62603 |
| 3 | 156 | 4.6 | 10 | 7.02 | 19.73 | 18.15 | 109.645152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.208 | 2.5 | 1.6968 / 55.5 | element 1 |
| 2 | 46.14 | 8.99 | air |  |
| 3 | -1818.168 | 2.5 | 1.6968 / 55.5 | element 2 |
| 4 | 133.948 | 0.2 | air |  |
| 5 | 58.265 | 5.25 | 1.80518 / 25.4 | element 3 |
| 6 | 96.187 | d6 | air |  |
| 7 | 100.538 | 7.83 | 1.741 / 52.7 | element 4 |
| 8 | -53.696 | 2 | 1.8061 / 33.3 | element 5 |
| 9 | -239.97 | 0.11 | air |  |
| 10 | 89.314 | 3.5 | 1.6968 / 55.5 | element 6 |
| 11 | 119.038 | 1.85 | air |  |
| 12 | 60.103 | 2.2 | 1.56732 / 42.8 | element 7 |
| 13 | 24.931 | 11.1 | 1.497 / 81.6 | element 8 |
| 14 | 907.113 | d14 | air |  |
| 15 | infinity | 2.4 | air | stop |
| 16 | -94.582 | 3.92 | 1.84666 / 23.8 | element 9 |
| 17 | -47.023 | 2 | 1.51823 / 59 | element 10 |
| 18 | 59.325 | 3 | air |  |
| 19 | -125 | 2 | 1.48749 / 70.2 | element 11 |
| 20 | 125 | d20 | air |  |
| 21 | -160.204 | 4.7 | 1.497 / 81.6 | element 12 |
| 22 | -49.856 | 0.1 | air |  |
| 23 | 76.802 | 8 | 1.48749 / 70.2 | element 13 |
| 24 | -50.609 | 2 | 1.8061 / 40.9 | element 14 |
| 25 | -212.723 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 94.92 | mm | 0.38 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.8 deg, position 1 | 27.75 | mm | 0.555 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 99.64 | mm | 0.399 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.8 deg, position 2 | 27.75 | mm | 0.555 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 156 | mm | 0.624 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 109.65 | mm | 0.439 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0 deg, position 3 | 27.75 | mm | 0.555 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
