# Camera lens, 9 elements, 84.11 mm, f/1.44

- lens: US7791824B2/embodiment-3
- source: US7791824B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.11
- f_number: 1.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 84.11 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.14.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.133 | 9.17 | 1.618 / 63.4 | element 1 |
| 2 | -717.758 | 0.1 | air |  |
| 3 | 41.946 | 9.89 | 1.8042 / 46.5 | element 2 |
| 4 | 122.418 | 1.27 | air |  |
| 5 | 232.638 | 2.5 | 1.69895 / 30.1 | element 3 |
| 6 | 30.27 | 2.06 | air |  |
| 7 | 37.178 | 7.91 | 1.497 / 81.6 | element 4 |
| 8 | 231.052 | 4.008 | air |  |
| 9 | -372.945 | 4.36 | 1.84666 / 23.8 | element 5 |
| 10 | -53.2 | 1.8 | 1.744 / 44.9 | element 6 |
| 11 | 30.337 | 13.552 | air |  |
| 12 | infinity | 4.51 | air | stop |
| 13 | -42.944 | 2.57 | 1.69895 / 30.1 | element 7 |
| 14 | 51.699 | 7.74 | 1.8042 / 46.5 | element 8 |
| 15 | -43.14 | 0.1 | air |  |
| 16 | 56.745 | 4.04 | 1.8042 / 46.5 | element 9 |
| 17 | 1000 | 36.97 | air |  |
| 18 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.11 | mm | 0.336 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
