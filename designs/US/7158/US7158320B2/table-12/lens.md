# Wide-angle lens, 10 elements, 20.48 mm, f/2.86

- lens: US7158320B2/table-12
- source: US7158320B2
- example: Table 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.48
- f_number: 2.86
- half_field_deg: 46.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 10 elements with spherical surfaces only. The focal length is
20.48 mm at f/2.86, with a half field of 46.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.269 | 2 | 1.58913 / 61.2 | element 1 |
| 2 | 20.119 | 6.87 | air |  |
| 3 | 48.531 | 2 | 1.559625 / 61.2 | element 2 |
| 4 | 19.727 | 6.05 | air |  |
| 5 | 89.373 | 9.03 | 1.58913 / 61.2 | element 3 |
| 6 | -61.508 | 1.5 | air |  |
| 7 | 24.467 | 1.05 | 1.772499 / 49.6 | element 4 |
| 8 | 9.621 | 3.86 | air |  |
| 9 | 37.997 | 4.55 | 1.805177 / 25.4 | element 5 |
| 10 | 609.94 | 0.1 | air |  |
| 11 | 49.94 | 9.34 | 1.51633 / 64.2 | element 6 |
| 12 | -13.87 | 0.5 | air |  |
| 13 | infinity | 5.6 | air | stop |
| 14 | -27.617 | 1.9 | 1.6727 / 32.1 | element 7 |
| 15 | 31.694 | 0.61 | air |  |
| 16 | 2706.86 | 1 | 1.805177 / 25.4 | element 8 |
| 17 | 43.627 | 3.58 | 1.48749 / 70.2 | element 9 |
| 18 | -19.991 | 0.1 | air |  |
| 19 | -96.27 | 3.06 | 1.772499 / 46.9 | element 10 |
| 20 | -23.12 | 35.88 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.48 | mm | 0.0819 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
