# Camera lens, 9 elements, 84.98 mm, f/1.44

- lens: US7791824B2/embodiment-2
- source: US7791824B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.98
- f_number: 1.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 84.98 mm at f/1.44.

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
| 1 | 67.992 | 10.01 | 1.618 / 63.4 | element 1 |
| 2 | -644.661 | 0.1 | air |  |
| 3 | 44.293 | 7.612 | 1.7725 / 49.6 | element 2 |
| 4 | 107.011 | 2.811 | air |  |
| 5 | 423.656 | 4.402 | 1.6727 / 32.2 | element 3 |
| 6 | 31.691 | 2.365 | air |  |
| 7 | 39.549 | 7.879 | 1.497 / 81.6 | element 4 |
| 8 | -1892.483 | 2.886 | air |  |
| 9 | -169.586 | 3.816 | 1.84666 / 23.8 | element 5 |
| 10 | -54.935 | 1.8 | 1.60562 / 43.7 | element 6 |
| 11 | 29.224 | 13.654 | air |  |
| 12 | infinity | 5.246 | air | stop |
| 13 | -32.92 | 2 | 1.68893 / 31.2 | element 7 |
| 14 | 88.868 | 6.85 | 1.8042 / 46.5 | element 8 |
| 15 | -40.746 | 0.1 | air |  |
| 16 | 76.063 | 4.128 | 1.8042 / 46.5 | element 9 |
| 17 | -172.864 | 35.864 | air |  |
| 18 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.726 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.98 | mm | 0.34 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
