# Camera lens, 7 elements, 44.9 mm, f/1.85

- lens: US8953260B2/embodiment-2
- source: US8953260B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.9
- f_number: 1.85
- half_field_deg: 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 44.9 mm at f/1.85, with a half field of
18.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.51 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 15.296 | 5.65 | 1.6968 / 55.5 | element 2 |
| 3 | 62.949 | 0.1 | air |  |
| 4 | 28.553 | 3.12 | 1.713 / 53.9 | element 3 |
| 5 | 90.302 | 2.89 | air |  |
| 6 | -198.933 | 1.1 | 1.618 / 63.4 | element 4 |
| 7 | 20.997 | 7.41 | air |  |
| 8 | infinity | 11.49 | air | stop in the patent, stop |
| 9 | 33.261 | 4.31 | 1.83481 / 42.7 | element 5 |
| 10 | -40.992 | 0.1 | air |  |
| 11 | 32.698 | 2.95 | 1.7725 / 49.6 | element 6 |
| 12 | 721.47 | 1.25 | air |  |
| 13 | -39.275 | 1.1 | 1.76182 / 26.6 | element 7 |
| 14 | 23.53 | 20.7 | air |  |
| 15 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.9 | mm | 0.18 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
