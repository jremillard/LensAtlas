# Zoom lens, 9 elements, 0.96 to 1.05 mm, f/5.64 to 5.9

- lens: US11484187B2/example-7
- source: US11484187B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.96 to 1.05
- f_number: 5.64 to 5.9
- half_field_deg: 54.75 to 41.55
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 0.96 to 1.05 mm at f/5.64 to 5.9, with a
half field of 54.75 to 41.55 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed. The patent heads the column νd, but the values are partly those of the glass catalogs for the e line, partly those for the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d12 |
|---|---|---|---|---|---|---|
| 1 | 0.96 | 5.64 | 54.75 | 11.5 | 0.28 | 0.581 |
| 2 | 1.05 | 5.9 | 41.55 | 2.9 | 0.551 | 0.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.6146 | 0.602 | air |  |
| 3 | -3.3604 | 0.313 | 1.9343 / 18.7 | element 2 |
| 4 | infinity | 0.5 | 1.80811 / 46.6 | element 3 |
| 5 | -1.5548 | 0.05 | air |  |
| 6 | 5.7019 | 0.7 | 1.82017 / 46.4 | element 4 |
| 7 | -2.0235 | d7 | air |  |
| 8 | -19.7784 | 0.385 | 2.01169 / 28.1 | element 5 |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | 0.473 | 2.01169 / 28.3 | element 6 |
| 12 | 1.7147 | d12 | air |  |
| 13 | infinity | 0.5 | 1.73234 / 54.7 | element 7 |
| 14 | -2.9114 | 0.06 | air |  |
| 15 | 1.5213 | 0.9 | 1.73234 / 54.5 | element 8 |
| 16 | -1.6229 | 0.3 | 2.01169 / 28.1 | element 9 |
| 17 | infinity | 0.1 | air |  |
| 18 | infinity | 0.3 | 1.523 / 65.1 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.6 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.96 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.75 deg, position 1 | 0.75 | mm | 0.015 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.05 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.55 deg, position 2 | 0.75 | mm | 0.015 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Normal and magnified observation are for the printed object distances OBJ 11.5 and 2.9; the image
  plane follows the last plate directly. The printed ω values are full angles of view, so half of
  each is used.
