# Zoom lens, 8 elements, 0.95 to 1.26 mm, f/5.31 to 6.26

- lens: US11484187B2/example-2
- source: US11484187B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.95 to 1.26
- f_number: 5.31 to 6.26
- half_field_deg: 52.15 to 31.1
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 8
elements with spherical surfaces only. The focal length is 0.95 to 1.26 mm at f/5.31 to 6.26, with a
half field of 52.15 to 31.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed. The patent heads the column νd, but the values are partly those of the glass catalogs for the e line, partly those for the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 0.95 | 5.31 | 52.15 | 12 | 0.26 | 0.62 |
| 2 | 1.26 | 6.26 | 31.1 | 3.5 | 0.68 | 0.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.88815 / 40.8 | element 1 |
| 2 | 0.7063 | 0.43 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | -2.4918 | 0.51 | 1.69979 / 55.3 | element 2 |
| 6 | -1.2267 | 0.09 | air |  |
| 7 | 4.2141 | 0.73 | 1.73234 / 54.5 | element 3 |
| 8 | -2.0953 | d8 | air |  |
| 9 | -2.6363 | 0.357 | 2.01169 / 28.1 | element 4 |
| 10 | -2.5243 | 0.02 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | infinity | 0.643 | 2.01169 / 28.3 | element 5 |
| 13 | 1.1524 | d13 | air |  |
| 14 | infinity | 0.48 | 1.88815 / 40.8 | element 6 |
| 15 | -2.2296 | 0.08 | air |  |
| 16 | 1.7072 | 0.823 | 1.59143 / 60.9 | element 7 |
| 17 | -2.6473 | 0.3 | 1.97189 / 17.3 | element 8 |
| 18 | -12.0134 | 1.188 | air |  |
| 19 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 20 | infinity | 0.02 | 1.515 / 64 |  |
| 21 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 22 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.95 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.15 deg, position 1 | 0.75 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.26 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.1 deg, position 2 | 0.75 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Normal and magnified observation are for the printed object distances OBJ 12 and 3.5; the image
  plane follows the last plate directly. The printed ω values are full angles of view, so half of
  each is used.
