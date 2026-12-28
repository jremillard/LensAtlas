# Zoom lens, 15 elements, 15.3 to 44.1 mm, f/2.8 to 3.5

- lens: US8908298B2/table-1
- source: US8908298B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 44.1
- f_number: 2.8 to 3.5
- half_field_deg: 18.8 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and electronic
imaging apparatus using the same". It has 15 elements with spherical surfaces only. The focal length
is 15.3 to 44.1 mm at f/2.8 to 3.5, with a half field of 18.8 to 6.4 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.8 | 18.8 | 7.233 | 3.676 | 7.762 | 6.31 | 0.528702 |
| 2 | 26 | 3.3 | 10.9 | 18.248 | 2.336 | 2.759 | 8.98 | 0.529125 |
| 3 | 44.1 | 3.5 | 6.4 | 29.206 | 1.25 | 0.6 | 8.509 | 0.528549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.291 | 1 | 1.834 / 37.3 | element 1 |
| 2 | 42.773 | 4.465 | 1.497 / 81.6 | element 2 |
| 3 | -81.069 | 1.561 | air |  |
| 4 | 31.248 | 3.48 | 1.497 / 81.6 | element 3 |
| 5 | 136.645 | d5 | air |  |
| 6 | -64.943 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 20.797 | 0.632 | air |  |
| 8 | 421.459 | 1 | 1.6024 / 60.8 | element 5 |
| 9 | 8.63 | 2.222 | 1.81102 / 25.2 | element 6 |
| 10 | 21.76 | 3.826 | air |  |
| 11 | -14.583 | 0.9 | 1.6 / 65.3 | element 7 |
| 12 | 148.081 | d12 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 45.837 | 2.457 | 1.48788 / 70.2 | element 8 |
| 15 | -8.015 | 0.9 | 1.70013 / 54.4 | element 9 |
| 16 | -16.457 | d16 | air |  |
| 17 | 14.673 | 2.714 | 1.772 / 49.7 | element 10 |
| 18 | -99.134 | 0.1 | air |  |
| 19 | 11.61 | 3.074 | 1.497 / 81.6 | element 11 |
| 20 | -28.753 | 1.4 | 1.80486 / 35.8 | element 12 |
| 21 | 8.976 | 0.922 | air |  |
| 22 | 39.215 | 3.675 | 1.70519 / 53.6 | element 13 |
| 23 | -20.425 | 1.493 | air |  |
| 24 | -9.666 | 3.809 | 1.847 / 23.8 | element 14 |
| 25 | -13.807 | 7.487 | air |  |
| 26 | 22.698 | 2 | 1.48749 / 70.2 | element 15 |
| 27 | 79.352 | d27 | air |  |
| 28 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 29 | infinity | 2.02 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.00765 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.8 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.9 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 44.1 | mm | 0.176 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.4 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.01006), `ih_2` (calculated 5.01057), `ih_3` (calculated
  5.03959): the printed height may be that of the image sensor, or a rounded field angle.
