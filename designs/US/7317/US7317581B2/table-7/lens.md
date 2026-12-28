# Zoom lens, 10 elements, 10.61 to 18 mm, f/3.6 to 4.9

- lens: US7317581B2/table-7
- source: US7317581B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.61 to 18
- f_number: 3.6 to 4.9
- half_field_deg: 85.8 to 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Fisheye lens system and a fisheye zoom lens
system". It has 10 elements with spherical surfaces only. The focal length is 10.61 to 18 mm at
f/3.6 to 4.9, with a half field of 85.8 to 45.7 degrees. The table gives 3 positions.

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
| 1 | 10.61 | 3.6 | 85.8 | 18.77 | 37.087523 |
| 2 | 14 | 4.2 | 59.9 | 11.58 | 43.921917 |
| 3 | 18 | 4.9 | 45.7 | 6.58 | 51.980877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.173 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 21.887 | 9.86 | air |  |
| 3 | 29.523 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 13.364 | 6.19 | air |  |
| 5 | -100.706 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | 24.928 | 0.65 | air |  |
| 7 | 20.485 | 7.71 | 1.69895 / 30.1 | element 4 |
| 8 | -15 | 2.58 | 1.804 / 46.6 | element 5 |
| 9 | -236.216 | d9 | air |  |
| 10 | infinity | 1.2 | air | stop in the patent, stop |
| 11 | 56.329 | 2.45 | 1.64769 / 33.8 | 10 in the patent, element 6 |
| 12 | -61.564 | 0.1 | air | 11 in the patent |
| 13 | 21.705 | 4.48 | 1.48749 / 70.2 | 12 in the patent, element 7 |
| 14 | -16.595 | 6.54 | 1.834 / 37.2 | 13 in the patent, element 8 |
| 15 | -45.175 | 0.96 | air | 14 in the patent |
| 16 | 4867.248 | 1.5 | 1.80518 / 25.4 | 15 in the patent, element 9 |
| 17 | 21.874 | 1.65 | air | 16 in the patent |
| 18 | 61.229 | 2.77 | 1.6516 / 58.5 | 17 in the patent, element 10 |
| 19 | -23.031 | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.61 | mm | 0.0424 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.08 | mm | 0.148 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.91 | mm | 0.176 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.98 | mm | 0.208 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
