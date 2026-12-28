# Zoom lens, 9 elements, 0.99 to 1.08 mm, f/5.48 to 5.67

- lens: US11484187B2/example-9
- source: US11484187B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99 to 1.08
- f_number: 5.48 to 5.67
- half_field_deg: 55.25 to 40.2
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 0.99 to 1.08 mm at f/5.48 to 5.67, with a
half field of 55.25 to 40.2 degrees. The table gives 2 positions.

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
| 1 | 0.99 | 5.48 | 55.25 | 12 | 0.26 | 0.62 |
| 2 | 1.08 | 5.67 | 40.2 | 2.85 | 0.602 | 0.278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.7129 | 0.518 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.1 |  |
| 4 | infinity | 0.11 | air |  |
| 5 | -2.2813 | 0.52 | 1.51825 / 63.9 | element 2 |
| 6 | -1.5684 | 0.08 | air |  |
| 7 | 2.1863 | 0.719 | 1.69979 / 55.3 | element 3 |
| 8 | -2.1826 | d8 | air |  |
| 9 | -7.1754 | 0.31 | 1.88815 / 40.5 | element 4 |
| 10 | -9.7269 | 0.03 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 11.6454 | 0.4 | 1.77621 / 49.4 | element 5 |
| 13 | -4.0836 | 0.325 | 2.01169 / 28.1 | element 6 |
| 14 | 1.8826 | d14 | air |  |
| 15 | 5.7087 | 0.48 | 1.88815 / 40.5 | element 7 |
| 16 | -6.6163 | 0.08 | air |  |
| 17 | 1.5481 | 0.93 | 1.73234 / 54.5 | element 8 |
| 18 | -2.0839 | 0.3 | 2.01169 / 28.1 | element 9 |
| 19 | 13.7216 | 0.45 | air |  |
| 20 | infinity | 0.4 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.99 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.25 deg, position 1 | 0.75 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 1.08 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.2 deg, position 2 | 0.75 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |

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
