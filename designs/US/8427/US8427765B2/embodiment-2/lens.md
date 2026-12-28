# Camera lens, 5 elements, 31.01 mm, f/2.02

- lens: US8427765B2/embodiment-2
- source: US8427765B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.01
- f_number: 2.02
- half_field_deg: 25.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Large caliber standard lens". It has
5 elements with spherical surfaces only. The focal length is 31.01 mm at f/2.02, with a half field
of 25.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.08 | 3.25 | 1.6968 / 55.5 | element 1 |
| 2 | 35 | 0.33 | air |  |
| 3 | 12 | 1.98 | 1.76182 / 26.6 | element 2 |
| 4 | 8.68 | 5 | air |  |
| 5 | infinity | 5.07 | air | stop in the patent, stop |
| 6 | -8.53 | 0.9 | 1.84666 / 23.8 | element 3 |
| 7 | -39.37 | 0.21 | air |  |
| 8 | -29.5 | 3.24 | 1.883 / 40.8 | element 4 |
| 9 | -11.69 | 0.33 | air |  |
| 10 | 147.5 | 3.46 | 1.883 / 40.8 | element 5 |
| 11 | -28.86 | 21.58 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.01 | mm | 0.124 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
