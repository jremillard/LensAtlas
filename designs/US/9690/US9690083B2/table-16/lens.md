# Zoom lens, 14 elements, 15.45 to 44.55 mm, f/2.9 to 3.5

- lens: US9690083B2/table-16
- source: US9690083B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.55
- f_number: 2.9 to 3.5
- half_field_deg: 17.7 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 44.55 mm at f/2.9 to 3.5, with a half field of 17.7 to 5.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.9 | 17.7 | 2.5 | 5.31 | 9.59 | 2.733919 |
| 2 | 26 | 3.4 | 10.3 | 9.56 | 5.36 | 2.49 | 2.729479 |
| 3 | 44.55 | 3.5 | 5.9 | 14.67 | 1.4 | 1.33 | 2.731982 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.808 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 21.433 | 6.1 | 1.497 / 81.6 | element 2 |
| 3 | 279.429 | 4.42 | air |  |
| 4 | 28.951 | 3.2 | 1.497 / 81.6 | element 3 |
| 5 | 199.646 | d5 | air |  |
| 6 | infinity | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 17.532 | 0.7 | air |  |
| 8 | -21.241 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 10.612 | 2.45 | 1.84666 / 23.8 | element 6 |
| 10 | -139.01 | 0.8 | air |  |
| 11 | -32.989 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 74.911 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 175.856 | 2.65 | 1.762 / 40.1 | element 8 |
| 15 | -9.259 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -37.092 | d16 | air |  |
| 17 | 10.392 | 4.35 | 1.62041 / 60.3 | element 10 |
| 18 | 344.176 | 0.1 | air |  |
| 19 | 9.997 | 3.5 | 1.497 / 81.6 | element 11 |
| 20 | -16.204 | 1 | 1.79952 / 42.2 | element 12 |
| 21 | 7.766 | 0.45 | air |  |
| 22 | 12.117 | 4.55 | 1.83481 / 42.7 | element 13 |
| 23 | -18.232 | 0.7 | air |  |
| 24 | -8.477 | 4.55 | 1.80518 / 25.4 | element 14 |
| 25 | -22.81 | 7.43 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.74 | mm | 0.011 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.7 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.74 | mm | 0.013 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.3 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 44.55 | mm | 0.178 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.74 | mm | 0.0223 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
