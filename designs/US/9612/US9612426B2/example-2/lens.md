# Camera lens, 11 elements, 1 mm, f/1.9

- lens: US9612426B2/example-2
- source: US9612426B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.510284 | 0.0471 | 1.84666 / 23.83 | element 1 |
| 2 | -22.964618 | 0.0013 | air |  |
| 3 | 0.521578 | 0.1157 | 1.59522 / 67.74 | element 2 |
| 4 | 2.125656 | 0.0021 | air |  |
| 5 | 0.495629 | 0.1146 | 1.48749 / 70.23 | element 3 |
| 6 | 0.547421 | 0.0359 | air |  |
| 7 | 1.823497 | 0.016 | 1.71736 / 29.52 | element 4 |
| 8 | 0.277157 | 0.0571 | air |  |
| 9 | 0.287194 | 0.0848 | 1.59522 / 67.74 | element 5 |
| 10 | -1.507941 | 0.014 | 1.673 / 38.15 | element 6 |
| 11 | 0.287233 | 0.0846 | air |  |
| 12 | infinity | 0.0707 | air | stop |
| 13 | -0.356522 | 0.0141 | 1.84666 / 23.83 | element 7 |
| 14 | 1.517753 | 0.0547 | 1.92286 / 20.88 | element 8 |
| 15 | -0.486478 | 0.1311 | air |  |
| 16 | 2.593858 | 0.0755 | 1.7725 / 49.6 | element 9 |
| 17 | -0.666995 | 0.0137 | air |  |
| 18 | 0.935655 | 0.1045 | 1.618 / 63.33 | element 10 |
| 19 | -0.471395 | 0.0201 | 1.62004 / 36.26 | element 11 |
| 20 | 1.812877 | 0.3918 | air |  |
| 21 | infinity | 0.0133 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0027 | air |  |
| 23 | infinity | 0.0173 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.0768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
