# Zoom lens, 9 elements, 1.01 to 1.07 mm, f/5.66 to 5.74

- lens: US11484187B2/example-8
- source: US11484187B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.01 to 1.07
- f_number: 5.66 to 5.74
- half_field_deg: 51.55 to 39.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.01 to 1.07 mm at f/5.66 to 5.74, with a
half field of 51.55 to 39.7 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1.01 | 5.66 | 51.55 | 12 | 0.26 | 0.62 |
| 2 | 1.07 | 5.74 | 39.7 | 2.85 | 0.6 | 0.284 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.7265 | 0.51 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.11 | air |  |
| 5 | -2.1754 | 0.52 | 1.51825 / 63.9 | element 2 |
| 6 | -1.5852 | 0.08 | air |  |
| 7 | 2.6313 | 0.77 | 1.82017 / 46.4 | element 3 |
| 8 | -2.4479 | d8 | air |  |
| 9 | -6.3004 | 0.31 | 2.01169 / 28.1 | element 4 |
| 10 | -11.9369 | 0.02 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 14.9442 | 0.4 | 2.01169 / 28.1 | element 5 |
| 13 | -2.3569 | 0.3 | 1.85504 / 23.6 | element 6 |
| 14 | 1.5468 | d14 | air |  |
| 15 | 6.7294 | 0.48 | 1.88815 / 40.5 | element 7 |
| 16 | -8.405 | 0.08 | air |  |
| 17 | 1.5307 | 0.93 | 1.73234 / 54.5 | element 8 |
| 18 | -2.1409 | 0.3 | 2.01169 / 28.1 | element 9 |
| 19 | 11.0751 | 0.45 | air |  |
| 20 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.01 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 51.55 deg, position 1 | 0.75 | mm | 0.015 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 1.07 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.7 deg, position 2 | 0.75 | mm | 0.015 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image, object distance.
- Normal and magnified observation are for the printed object distances OBJ 12 and 2.85; the image
  plane follows the last plate directly. The printed ω values are full angles of view, so half of
  each is used.
