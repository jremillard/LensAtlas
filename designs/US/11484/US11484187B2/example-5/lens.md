# Zoom lens, 9 elements, 0.98 to 1.14 mm, f/5.33 to 5.82

- lens: US11484187B2/example-5
- source: US11484187B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.98 to 1.14
- f_number: 5.33 to 5.82
- half_field_deg: 53.65 to 36.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 0.98 to 1.14 mm at f/5.33 to 5.82, with a
half field of 53.65 to 36.9 degrees. The table gives 2 positions.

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
| 1 | 0.98 | 5.33 | 53.65 | 11.5 | 0.25 | 0.549 |
| 2 | 1.14 | 5.82 | 36.9 | 3.25 | 0.527 | 0.272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.5874 | 0.552 | air |  |
| 3 | -0.8605 | 0.393 | 2.01169 / 28.1 | element 2 |
| 4 | -1.0217 | 0.06 | air |  |
| 5 | 2.0638 | 0.7 | 1.82017 / 46.4 | element 3 |
| 6 | -0.92 | 0.3 | 1.85504 / 23.6 | element 4 |
| 7 | -1.8345 | d7 | air |  |
| 8 | -3.3916 | 0.459 | 1.88815 / 40.5 | element 5 |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | 13.6515 | 0.599 | 2.01169 / 28.1 | element 6 |
| 12 | 1.6354 | d12 | air |  |
| 13 | 2.5409 | 0.675 | 1.88815 / 40.5 | element 7 |
| 14 | -7.4142 | 0.1 | air |  |
| 15 | 1.8079 | 0.93 | 1.69979 / 55.3 | element 8 |
| 16 | -1.286 | 0.3 | 2.01169 / 28.1 | element 9 |
| 17 | -13.7738 | 0.1 | air |  |
| 18 | infinity | 0.3 | 1.523 / 65.1 |  |
| 19 | infinity | 0.283 | air |  |
| 20 | infinity | 0.6 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.65 deg, position 1 | 0.75 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.14 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 36.9 deg, position 2 | 0.75 | mm | 0.015 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Normal and magnified observation are for the printed object distances OBJ 11.5 and 3.25; the image
  plane follows the last plate directly. The printed ω values are full angles of view, so half of
  each is used.
