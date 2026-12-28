# Zoom lens, 10 elements, 10.71 to 17.7 mm, f/3.6 to 4.8

- lens: US7317581B2/table-8
- source: US7317581B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.71 to 17.7
- f_number: 3.6 to 4.8
- half_field_deg: 87.2 to 46.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 10.71 to 17.7 mm at
f/3.6 to 4.8, with a half field of 87.2 to 46.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 10.71 | 3.6 | 87.2 | 17.59 | 38.984095 |
| 2 | 14 | 4.2 | 60.6 | 10.77 | 45.636341 |
| 3 | 17.7 | 4.8 | 46.8 | 6.13 | 53.110875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.097 | 1.7 | 1.72916 / 54.7 | element 1 |
| 2 | 19.094 | 8.37 | air |  |
| 3 | 24.296 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 15.375 | 6.67 | air |  |
| 5 | -102.618 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | 20.055 | 0.84 | air |  |
| 7 | 19.572 | 9.39 | 1.69895 / 30.1 | element 4 |
| 8 | -15 | 1.2 | 1.804 / 46.6 | element 5 |
| 9 | -775.094 | d9 | air |  |
| 10 | infinity | 1.2 | air | stop in the patent, stop |
| 11 | 107.747 | 2.45 | 1.65128 / 38.3 | 10 in the patent, element 6 |
| 12 | -76.232 | 0.1 | air | 11 in the patent |
| 13 | 25.406 | 4.48 | 1.497 / 81.6 | 12 in the patent, element 7 |
| 14 | -15.138 | 6.54 | 1.883 / 40.8 | 13 in the patent, element 8 |
| 15 | -35.872 | 2.7 | air | 14 in the patent |
| 16 | 159.879 | 1.5 | 1.80518 / 25.4 | 15 in the patent, element 9 |
| 17 | 25.759 | 0.6 | air | 16 in the patent |
| 18 | 58.471 | 2.77 | 1.6968 / 55.5 | 17 in the patent, element 10 |
| 19 | -26.477 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.71 | mm | 0.0428 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39 | mm | 0.156 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.65 | mm | 0.183 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.14 | mm | 0.213 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
