# Camera lens, 12 elements, 84 mm, f/1.86

- lens: US10754169B2/embodiment-3
- source: US10754169B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84
- f_number: 1.86
- half_field_deg: 14.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 84 mm at
f/1.86, with a half field of 14.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.298 | 4.52 | 1.8515 / 40.8 | element 1 |
| 2 | 114.641 | 0.15 | air |  |
| 3 | 48.128 | 8.4 | 1.59522 / 67.7 | element 2 |
| 4 | 563.894 | 0.15 | air |  |
| 5 | 44.062 | 2.99 | 1.83481 / 42.7 | element 3 |
| 6 | 51.161 | 3.3 | air |  |
| 7 | 671.489 | 1.8 | 1.6398 / 34.5 | element 4 |
| 8 | 27.804 | 15.15 | air |  |
| 9 | 66.262 | 1.2 | 1.72825 / 28.5 | element 5 |
| 10 | 23.192 | 6.44 | 1.8515 / 40.8 | element 6 |
| 11 | 266.131 | 2.5 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 97.709 | 1 | 1.51742 / 52.4 | element 7 |
| 14 | 31.177 | 4.35 | air |  |
| 15 | -44.176 | 4.6 | 1.80809 / 22.8 | element 8 |
| 16 | -21.698 | 1 | 1.62004 / 36.3 | element 9 |
| 17 | 81.987 | 2.73 | air |  |
| 18 | 70.211 | 8.51 | 1.72916 / 54.7 | element 10 |
| 19 | -25.271 | 1.2 | 1.90366 / 31.3 | element 11 |
| 20 | -65.965 | 4.44 | air |  |
| 21 | 87.994 | 4.2 | 1.8515 / 40.8 | element 12 |
| 22 | -1041.667 | 37.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.99 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.44 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
