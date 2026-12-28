# Zoom lens, 14 elements, 15.29 to 43.2 mm, f/2.9

- lens: US9784950B2/table-13
- source: US9784950B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.29 to 43.2
- f_number: 2.9
- half_field_deg: 17.9 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.29 to 43.2 mm at f/2.9, with a half field of 17.9 to 6.1 degrees. The table gives 3 positions.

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
| 1 | 15.29 | 2.9 | 17.9 | 2.5 | 12.56 | 6.4 | 5.502365 |
| 2 | 26 | 2.9 | 10.4 | 11.73 | 8.72 | 1 | 5.507931 |
| 3 | 43.2 | 2.9 | 6.1 | 17.4 | 1.6 | 2.46 | 5.502466 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.158 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 38.658 | 3.7 | 1.497 / 81.6 | element 2 |
| 3 | -222.787 | 4.41 | air |  |
| 4 | 22.703 | 3.3 | 1.48749 / 70.2 | element 3 |
| 5 | 111.448 | d5 | air |  |
| 6 | -51.534 | 0.9 | 1.755 / 52.3 | element 4 |
| 7 | 10.958 | 1.4 | air |  |
| 8 | -18.976 | 1 | 1.72916 / 54.7 | element 5 |
| 9 | -43.739 | 0.1 | air |  |
| 10 | 16.919 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | 500 | 0.9 | 1.72916 / 54.7 | element 7 |
| 12 | 26.515 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 62.812 | 2.4 | 1.60311 / 60.7 | element 8 |
| 15 | -11.557 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -26.419 | d16 | air |  |
| 17 | 10.989 | 2.1 | 1.618 / 63.4 | element 10 |
| 18 | 413.942 | 0.1 | air |  |
| 19 | 12.126 | 2.98 | 1.43875 / 95 | element 11 |
| 20 | -39.367 | 1 | 1.7432 / 49.3 | element 12 |
| 21 | 10.186 | 3.08 | air |  |
| 22 | 20.988 | 4.09 | 1.804 / 46.6 | element 13 |
| 23 | -27.625 | 1.41 | air |  |
| 24 | -8.539 | 0.95 | 1.8 / 29.9 | element 14 |
| 25 | -22.601 | 5 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.29 | mm | 0.0612 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.9 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.4 deg, position 2 | 4.7 | mm | 0.094 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 43.2 | mm | 0.173 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
