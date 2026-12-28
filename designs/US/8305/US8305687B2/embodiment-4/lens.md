# Camera lens, 19 elements, 72.2 mm, f/2.9

- lens: US8305687B2/embodiment-4
- source: US8305687B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.2
- f_number: 2.9
- half_field_deg: 17.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens". It has 19
elements with spherical surfaces only. The focal length is 72.2 mm at f/2.9, with a half field of
17.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.823 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 66.629 | 12 | 1.48749 / 70.4 | element 2 |
| 3 | 1132.635 | 0.1 | air |  |
| 4 | 67.779 | 9 | 1.497 / 81.6 | element 3 |
| 5 | 191.831 | 13.023 | air |  |
| 6 | 75.511 | 2.5 | 1.7552 / 27.5 | element 4 |
| 7 | 54.624 | 1.842 | air |  |
| 8 | 63.569 | 11.5 | 1.62299 / 58.1 | element 5 |
| 9 | infinity | 2.52 | air |  |
| 10 | infinity | 1.5 | 1.72825 / 28.3 | element 6 |
| 11 | 30.454 | 6.933 | air |  |
| 12 | -88.565 | 1.5 | 1.48749 / 70.4 | element 7 |
| 13 | 35.7 | 6.5 | 1.92286 / 20.9 | element 8 |
| 14 | infinity | 2.7 | air |  |
| 15 | -65.715 | 1.5 | 1.883 / 40.8 | element 9 |
| 16 | infinity | 35.169 | air |  |
| 17 | infinity | 4 | 1.7433 / 49.2 | element 10 |
| 18 | -93.48 | 0.1 | air |  |
| 19 | 89.639 | 8 | 1.48749 / 70.4 | element 11 |
| 20 | -62.002 | 2 | 1.80518 / 25.5 | element 12 |
| 21 | -184.351 | 10.678 | air |  |
| 22 | infinity | 1 | air | stop in the patent, stop |
| 23 | 43.529 | 2 | 1.84666 / 23.8 | element 13 |
| 24 | 26.385 | 7.68 | 1.7725 / 49.6 | element 14 |
| 25 | 48.636 | 15.534 | air |  |
| 26 | 67.884 | 9 | 1.84666 / 23.8 | element 15 |
| 27 | -33.992 | 1.5 | 1.7495 / 35 | element 16 |
| 28 | 25.363 | 5 | 1.84666 / 23.8 | element 17 |
| 29 | 38.192 | 4.283 | air |  |
| 30 | 54.56 | 10 | 1.497 / 81.6 | element 18 |
| 31 | -26.533 | 3 | 1.92286 / 20.9 | element 19 |
| 32 | -66.25 | 57.918 | air |  |
| 33 | infinity | 3 | 1.51872 / 64.2 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.2 | mm | 0.289 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
