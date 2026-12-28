# Telephoto lens, 7 elements, 294.98 mm, f/4.15

- lens: US7158320B2/table-11
- source: US7158320B2
- example: Table 11, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.98
- f_number: 4.15
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 7 elements with spherical surfaces only. The focal length is
294.98 mm at f/4.15, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.85 | 11 | 1.48749 / 70.2 | element 1 |
| 2 | -158.341 | 4 | 1.721507 / 29.2 | element 2 |
| 3 | -1489.317 | 0.15 | air |  |
| 4 | 65.26 | 9.1 | 1.48749 / 70.2 | element 3 |
| 5 | 164.434 | 59.51 | air |  |
| 6 | 32.371 | 4.43 | 1.58913 / 61.2 | element 4 |
| 7 | 29.906 | 14.82 | air |  |
| 8 | infinity | 2.18 | air | stop |
| 9 | 69.758 | 3.6 | 1.592701 / 35.3 | element 5 |
| 10 | -251.155 | 2 | air |  |
| 11 | -73.122 | 1.7 | 1.772499 / 49.6 | element 6 |
| 12 | 91.481 | 30.5 | air |  |
| 13 | infinity | 2.5 | air |  |
| 14 | 592.425 | 2 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | 82 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.98 | mm | 1.18 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
