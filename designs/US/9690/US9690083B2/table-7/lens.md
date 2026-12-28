# Zoom lens, 14 elements, 15.45 to 43.7 mm, f/2.9 to 3

- lens: US9690083B2/table-7
- source: US9690083B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.7
- f_number: 2.9 to 3
- half_field_deg: 17.5 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 43.7 mm at f/2.9 to 3, with a half field of 17.5 to 6 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.9 | 17.5 | 2.6 | 9.21 | 8.85 | 2.584094 |
| 2 | 26 | 3 | 10.2 | 11.94 | 6.48 | 2.25 | 2.580148 |
| 3 | 43.7 | 3 | 6 | 17.78 | 1.64 | 1.25 | 2.582103 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.033 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 37.629 | 5.3 | 1.497 / 81.6 | element 2 |
| 3 | -206.928 | 4.45 | air |  |
| 4 | 23.718 | 3.9 | 1.497 / 81.6 | element 3 |
| 5 | 128.916 | d5 | air |  |
| 6 | -72.179 | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 26.493 | 0.5 | air |  |
| 8 | -77.883 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 9.781 | 2.45 | 1.84666 / 23.8 | element 6 |
| 10 | 568.348 | 0.45 | air |  |
| 11 | -31.22 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 43.32 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 39.879 | 2.6 | 1.6968 / 55.5 | element 8 |
| 15 | -9.873 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -27.913 | d16 | air |  |
| 17 | 10.168 | 6.55 | 1.62041 / 60.3 | element 10 |
| 18 | 46.935 | 0.75 | air |  |
| 19 | 12.674 | 3.5 | 1.497 / 81.6 | element 11 |
| 20 | -11.279 | 1 | 1.834 / 37.2 | element 12 |
| 21 | 8.211 | 0.25 | air |  |
| 22 | 10.03 | 2.95 | 1.83481 / 42.7 | element 13 |
| 23 | -19.1 | 1.1 | air |  |
| 24 | -8.053 | 1 | 1.7725 / 49.6 | element 14 |
| 25 | -31.46 | 5.08 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.58 | mm | 0.0103 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.5 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.58 | mm | 0.013 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.58 | mm | 0.0219 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.0 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
