# Camera lens, 7 elements, 46.33 mm, f/1.84

- lens: US8953260B2/embodiment-1
- source: US8953260B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.33
- f_number: 1.84
- half_field_deg: 17.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 46.33 mm at f/1.84, with a half field of
17.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.807 | 1.3 | 1.87387 / 28.7 | element 1 |
| 2 | 16.174 | 5.49 | 1.7139 / 53.2 | element 2 |
| 3 | 60.506 | 0.1 | air |  |
| 4 | 33.39 | 2.87 | 1.79824 / 45.1 | element 3 |
| 5 | 94.571 | 2.99 | air |  |
| 6 | -156.34 | 1.2 | 1.61799 / 63.4 | element 4 |
| 7 | 22.456 | 6.81 | air |  |
| 8 | infinity | 12.88 | air | stop in the patent, stop |
| 9 | 34.75 | 4.41 | 1.83481 / 42.7 | element 5 |
| 10 | -44.687 | 0.5 | air |  |
| 11 | 33.66 | 2.94 | 1.83481 / 42.7 | element 6 |
| 12 | 287.183 | 1.34 | air |  |
| 13 | -43.649 | 1.2 | 1.76495 / 24.9 | element 7 |
| 14 | 24.24 | 21.48 | air |  |
| 15 | infinity | 2.8 | 1.51679 / 64.2 |  |
| 16 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.33 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
