# Telephoto lens, 13 elements, 290.9 mm, f/2.88

- lens: US10754169B2/embodiment-5
- source: US10754169B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 290.9
- f_number: 2.88
- half_field_deg: 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 13 elements with spherical surfaces only. The focal length is
290.9 mm at f/2.88, with a half field of 4.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.824 | 8.43 | 1.48749 / 70.2 | element 1 |
| 2 | 1198.093 | 0.15 | air |  |
| 3 | 85.877 | 21.74 | 1.43875 / 94.9 | element 2 |
| 4 | -442.638 | 10.04 | air |  |
| 5 | -365.863 | 2.4 | 1.67003 / 47.2 | element 3 |
| 6 | 259.063 | 38.82 | air |  |
| 7 | 68.899 | 7.73 | 2.001 / 29.1 | element 4 |
| 8 | 352.468 | 0.76 | air |  |
| 9 | 620.96 | 2.4 | 1.738 / 32.3 | element 5 |
| 10 | 42.14 | 23.39 | air |  |
| 11 | 59.08 | 1.2 | 1.57501 / 41.5 | element 6 |
| 12 | 28.43 | 11.48 | 1.58913 / 61.1 | element 7 |
| 13 | 195.411 | 9.57 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 474.739 | 1 | 1.83481 / 42.7 | element 8 |
| 16 | 54.044 | 4.63 | air |  |
| 17 | -72.446 | 5.38 | 1.80809 / 22.8 | element 9 |
| 18 | -27.587 | 1 | 1.738 / 32.3 | element 10 |
| 19 | 184.441 | 2.32 | air |  |
| 20 | 100.789 | 8.01 | 1.48749 / 70.2 | element 11 |
| 21 | -36.562 | 1.2 | 1.80518 / 25.5 | element 12 |
| 22 | -55.807 | 33.25 | air |  |
| 23 | 143.591 | 9.67 | 1.84666 / 23.8 | element 13 |
| 24 | -1039.96 | 77.08 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 290.9 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 77.08 | mm | 0.308 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.25 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
