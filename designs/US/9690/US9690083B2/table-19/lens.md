# Zoom lens, 14 elements, 15.45 to 43.3 mm, f/2.9

- lens: US9690083B2/table-19
- source: US9690083B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.3
- f_number: 2.9
- half_field_deg: 17.4 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 43.3 mm at f/2.9, with a half field of 17.4 to 6 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.9 | 17.4 | 2.6 | 8.25 | 7.57 | 2.961405 |
| 2 | 26 | 2.9 | 10.2 | 10.6 | 5.8 | 2.02 | 2.959231 |
| 3 | 43.3 | 2.9 | 6 | 15.36 | 1.73 | 1.32 | 2.964236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.193 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 30.335 | 4.3 | 1.497 / 81.6 | element 2 |
| 3 | -443.863 | 3.91 | air |  |
| 4 | 23.306 | 3.9 | 1.497 / 81.6 | element 3 |
| 5 | 230.761 | d5 | air |  |
| 6 | -55.437 | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 17.822 | 0.7 | air |  |
| 8 | -1676.358 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 8.22 | 2.5 | 1.84666 / 23.8 | element 6 |
| 10 | 94.632 | 0.8 | air |  |
| 11 | -22.977 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 83.527 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 40.633 | 2.9 | 1.6968 / 55.5 | element 8 |
| 15 | -9.045 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -21.935 | d16 | air |  |
| 17 | 12.845 | 5.5 | 1.5924 / 68.3 | element 10 |
| 18 | 26.655 | 0.1 | air |  |
| 19 | 9.6 | 3.4 | 1.497 / 81.6 | element 11 |
| 20 | 159.172 | 1 | 1.8061 / 33.3 | element 12 |
| 21 | 8.174 | 0.65 | air |  |
| 22 | 14.881 | 2.6 | 1.83481 / 42.7 | element 13 |
| 23 | -34.835 | 2 | air |  |
| 24 | -9.404 | 1 | 1.713 / 53.9 | element 14 |
| 25 | -16.184 | 7.27 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.96 | mm | 0.0118 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.4 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.96 | mm | 0.013 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 43.3 | mm | 0.173 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.96 | mm | 0.0216 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.0 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
