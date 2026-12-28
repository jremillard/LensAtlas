# Zoom lens, 14 elements, 15.51 to 44.28 mm, f/2.9

- lens: US9784950B2/table-4
- source: US9784950B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.51 to 44.28
- f_number: 2.9
- half_field_deg: 17.6 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.51 to 44.28 mm at f/2.9, with a half field of 17.6 to 6 degrees. The table gives 3 positions.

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
| 1 | 15.51 | 2.9 | 17.6 | 1.65 | 9.66 | 10.48 | 0.559528 |
| 2 | 21.53 | 2.9 | 12.5 | 9.04 | 8 | 4.76 | 0.547569 |
| 3 | 44.28 | 2.9 | 6 | 18.89 | 1.67 | 1.24 | 0.510203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.47 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 31.462 | 4.3 | 1.497 / 81.6 | element 2 |
| 3 | -1288.781 | 4.8 | air |  |
| 4 | 31.049 | 3.3 | 1.48749 / 70.2 | element 3 |
| 5 | 300 | d5 | air |  |
| 6 | -271.357 | 1 | 1.72916 / 54.7 | element 4 |
| 7 | 24.869 | 1 | air |  |
| 8 | -24.895 | 1 | 1.72916 / 54.7 | element 5 |
| 9 | 14.025 | 1 | air |  |
| 10 | 13.811 | 2.3 | 1.84666 / 23.8 | element 6 |
| 11 | 106.194 | 1 | 1.7725 / 49.6 | element 7 |
| 12 | 20.845 | d12 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 61.019 | 2.6 | 1.6968 / 55.5 | element 8 |
| 15 | -10.237 | 1 | 1.85026 / 32.3 | element 9 |
| 16 | -23.289 | d16 | air |  |
| 17 | 19.488 | 2.2 | 1.6968 / 55.5 | element 10 |
| 18 | 90 | 0.3 | air |  |
| 19 | 9.058 | 3 | 1.497 / 81.6 | element 11 |
| 20 | 77.335 | 1 | 1.72342 / 38 | element 12 |
| 21 | 8.914 | 5.2 | air |  |
| 22 | 20.839 | 2.3 | 1.603 / 65.5 | element 13 |
| 23 | -31.652 | 2.5 | air |  |
| 24 | -9.926 | 1 | 1.56732 / 42.8 | element 14 |
| 25 | -16.919 | 9.28 | air |  |
| 26 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.51 | mm | 0.062 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.56 | mm | 0.00775 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.6 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.53 | mm | 0.0861 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.55 | mm | 0.0108 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.5 deg, position 2 | 4.7 | mm | 0.094 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 44.28 | mm | 0.177 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.0 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
