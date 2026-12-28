# Zoom lens, 14 elements, 15.48 to 43.72 mm, f/2.9

- lens: US9784950B2/table-16
- source: US9784950B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.48 to 43.72
- f_number: 2.9
- half_field_deg: 17.7 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.48 to 43.72 mm at f/2.9, with a half field of 17.7 to 6.1 degrees. The table gives 3 positions.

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
| 1 | 15.48 | 2.9 | 17.7 | 2.5 | 9.46 | 9.49 | 0.676762 |
| 2 | 26 | 2.9 | 10.4 | 12.22 | 6.84 | 2.4 | 0.675474 |
| 3 | 43.72 | 2.9 | 6.1 | 18.57 | 1.6 | 1.28 | 0.682873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.022 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 33.737 | 3.7 | 1.497 / 81.6 | element 2 |
| 3 | infinity | 4.58 | air |  |
| 4 | 24.408 | 3.3 | 1.48749 / 70.2 | element 3 |
| 5 | 160.088 | d5 | air |  |
| 6 | -39.224 | 0.9 | 1.755 / 52.3 | element 4 |
| 7 | 11.146 | 1.28 | air |  |
| 8 | -23.058 | 1 | 1.72916 / 54.7 | element 5 |
| 9 | -86.125 | 0.1 | air |  |
| 10 | 15.389 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | 500 | 0.9 | 1.72916 / 54.7 | element 7 |
| 12 | 21.977 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 61.966 | 2.4 | 1.60311 / 60.7 | element 8 |
| 15 | -11.543 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -23.543 | d16 | air |  |
| 17 | 11.096 | 2.1 | 1.618 / 63.4 | element 10 |
| 18 | -132.586 | 0.1 | air |  |
| 19 | 12.995 | 3.26 | 1.43875 / 95 | element 11 |
| 20 | -19.17 | 1 | 1.744 / 44.8 | element 12 |
| 21 | 11.064 | 3.92 | air |  |
| 22 | 21.949 | 3.99 | 1.8061 / 33.3 | element 13 |
| 23 | -31.758 | 1.32 | air |  |
| 24 | -8.96 | 0.95 | 1.8081 / 22.8 | element 14 |
| 25 | -21.977 | 9.16 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.48 | mm | 0.0619 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.68 | mm | 0.00774 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.7 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.68 | mm | 0.013 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.4 deg, position 2 | 4.7 | mm | 0.094 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 43.72 | mm | 0.175 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.68 | mm | 0.0219 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
