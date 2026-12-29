# Camera lens, 9 elements, 84.95 mm, f/1.44

- lens: US7791824B2/embodiment-1
- source: US7791824B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.95
- f_number: 1.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 84.95 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.49.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.328 | 5.142 | 1.618 / 63.4 | element 1 |
| 2 | -503.431 | 0.1 | air |  |
| 3 | 57.278 | 8.976 | 1.497 / 81.6 | element 2 |
| 4 | 590.419 | 0.1 | air |  |
| 5 | 39.122 | 8.408 | 1.72916 / 54.7 | element 3 |
| 6 | 108.077 | 1.52 | air |  |
| 7 | 166.262 | 2.5 | 1.68893 / 31.2 | element 4 |
| 8 | 30.27 | 10.96 | air |  |
| 9 | -118.006 | 3.05 | 1.84666 / 23.8 | element 5 |
| 10 | -61.142 | 1.8 | 1.54072 / 47.2 | element 6 |
| 11 | 39.859 | 19.349 | air |  |
| 12 | infinity | 3.18 | air | stop |
| 13 | -98.407 | 2 | 1.69895 / 30.1 | element 7 |
| 14 | 50.395 | 6.683 | 1.8042 / 46.5 | element 8 |
| 15 | -67.563 | 0.2 | air |  |
| 16 | 57.545 | 3.726 | 1.8042 / 46.5 | element 9 |
| 17 | 379.253 | 35.864 | air |  |
| 18 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.733 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.95 | mm | 0.34 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
