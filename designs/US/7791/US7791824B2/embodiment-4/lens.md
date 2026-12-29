# Camera lens, 9 elements, 84.02 mm, f/1.44

- lens: US7791824B2/embodiment-4
- source: US7791824B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.02
- f_number: 1.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 9
elements with spherical surfaces only. The focal length is 84.02 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.461 | 9.106 | 1.618 / 63.4 | element 1 |
| 2 | -353.881 | 0.1 | air |  |
| 3 | 40.112 | 9.848 | 1.8042 / 46.5 | element 2 |
| 4 | 147.822 | 0.778 | air |  |
| 5 | 224.791 | 2.5 | 1.71736 / 29.5 | element 3 |
| 6 | 29.131 | 2.047 | air |  |
| 7 | 35.404 | 6.484 | 1.497 / 81.6 | element 4 |
| 8 | 81.451 | 6.041 | air |  |
| 9 | -148.61 | 3.683 | 1.84666 / 23.8 | element 5 |
| 10 | -52.435 | 1.8 | 1.6485 / 53 | element 6 |
| 11 | 32.325 | 14.849 | air |  |
| 12 | infinity | 4.307 | air | stop |
| 13 | -47.483 | 2.382 | 1.72825 / 28.3 | element 7 |
| 14 | 61.565 | 7.266 | 1.816 / 46.6 | element 8 |
| 15 | -44.23 | 0.1 | air |  |
| 16 | 56.697 | 4.088 | 1.8042 / 46.5 | element 9 |
| 17 | 1000 | 37.01 | air |  |
| 18 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.02 | mm | 0.336 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
