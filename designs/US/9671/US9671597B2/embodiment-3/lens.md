# Camera lens, 16 elements, 17.1 mm, f/4

- lens: US9671597B2/embodiment-3
- source: US9671597B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.1
- f_number: 4
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens unit, imaging device, and monitoring
video camera". It has 16 elements with spherical surfaces only. The focal length is 17.1 mm at f/4,
with a half field of 14.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.744 | 2.5 | 1.788 / 47.37 | element 1 |
| 2 | 81.144 | 0.78 | air |  |
| 3 | 80.286 | 9.17 | 1.43875 / 94.94 | element 2 |
| 4 | 505.373 | 0.2 | air |  |
| 5 | 98.978 | 2.5 | 1.51742 / 52.43 | element 3 |
| 6 | 68.083 | 0.96 | air |  |
| 7 | 69.238 | 10.05 | 1.43875 / 94.94 | element 4 |
| 8 | 368.951 | 0.2 | air |  |
| 9 | 82.756 | 9.61 | 1.43875 / 94.94 | element 5 |
| 10 | 5833.436 | 6.436 | air |  |
| 11 | -104.036 | 2 | 1.59522 / 67.73 | element 6 |
| 12 | 211.482 | 0.2 | air |  |
| 13 | 86.251 | 7.34 | 1.8 / 29.84 | element 7 |
| 14 | -50.501 | 2 | 1.7432 / 49.34 | element 8 |
| 15 | 33.103 | 61.795 | air |  |
| 16 | -46.42 | 1.5 | 1.603 / 65.44 | element 9 |
| 17 | 16.928 | 2.36 | 1.85026 / 32.27 | element 10 |
| 18 | 30.729 | 62.699 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.9 | air |  |
| 21 | infinity | 3.5 | air | stop |
| 22 | 75.345 | 3.41 | 1.497 / 81.54 | element 11 |
| 23 | -86.106 | 1.7 | air |  |
| 24 | 70.964 | 3.31 | 1.497 / 81.54 | element 12 |
| 25 | -117.159 | 0.2 | air |  |
| 26 | 41.75 | 4.51 | 1.497 / 81.54 | element 13 |
| 27 | -45.32 | 1.5 | 1.834 / 37.16 | element 14 |
| 28 | 50.233 | 1.71 | air |  |
| 29 | 629.774 | 1.5 | 1.48749 / 70.24 | element 15 |
| 30 | 20 | 5.48 | 1.51742 / 52.43 | element 16 |
| 31 | -63.386 | 64.546 | air |  |
| 32 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.1 | mm | 0.0684 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.1 deg | 4 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
