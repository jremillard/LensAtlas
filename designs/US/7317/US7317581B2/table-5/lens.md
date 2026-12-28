# Zoom lens, 10 elements, 10.54 to 18 mm, f/3.6 to 4.9

- lens: US7317581B2/table-5
- source: US7317581B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.54 to 18
- f_number: 3.6 to 4.9
- half_field_deg: 84.2 to 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 10.54 to 18 mm at
f/3.6 to 4.9, with a half field of 84.2 to 45.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 10.54 | 3.6 | 84.2 | 18.03 | 37.007617 |
| 2 | 14 | 4.2 | 59.4 | 10.86 | 44.188717 |
| 3 | 18 | 4.9 | 45.5 | 5.99 | 52.516821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.146 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 21.107 | 10.53 | air |  |
| 3 | 33.45 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 14.368 | 6.39 | air |  |
| 5 | -99.851 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | 22.858 | 0.74 | air |  |
| 7 | 20.744 | 8.67 | 1.69895 / 30.1 | element 4 |
| 8 | -15 | 1.2 | 1.804 / 46.6 | element 5 |
| 9 | -149.965 | d9 | air |  |
| 10 | 62.461 | 2.45 | 1.64769 / 33.8 | element 6 |
| 11 | -62.461 | 0.7 | air |  |
| 12 | infinity | 0.7 | air | stop in the patent, stop |
| 13 | 22.449 | 4.48 | 1.497 / 81.6 | 12 in the patent, element 7 |
| 14 | -16.162 | 6.54 | 1.834 / 37.2 | 13 in the patent, element 8 |
| 15 | -42.045 | 1.17 | air | 14 in the patent |
| 16 | 284.711 | 1.45 | 1.80518 / 25.4 | 15 in the patent, element 9 |
| 17 | 21.819 | 1.68 | air | 16 in the patent |
| 18 | 60.349 | 2.77 | 1.6516 / 58.5 | 17 in the patent, element 10 |
| 19 | -24.133 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.54 | mm | 0.0422 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 44.18 | mm | 0.177 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.5 | mm | 0.21 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
