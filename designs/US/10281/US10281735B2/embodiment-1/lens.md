# Camera lens, 7 elements, 52.13 mm, f/1.45

- lens: US10281735B2/embodiment-1
- source: US10281735B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.13
- f_number: 1.45
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
incorporating the same". It has 7 elements with spherical surfaces only. The focal length is 52.13
mm at f/1.45, with a half field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 1 | air |  |
| 3 | 52.473 | 5.5 | 1.7725 / 49.6 | element 1 |
| 4 | 435.079 | 1.2 | air |  |
| 5 | 26.238 | 5 | 1.83481 / 42.7 | element 2 |
| 6 | 43.542 | 1.2 | air |  |
| 7 | 73.396 | 2 | 1.64769 / 33.8 | element 3 |
| 8 | 17.407 | 9 | air |  |
| 9 | infinity | 7.5 | air | stop |
| 10 | -18.407 | 2 | 1.80518 / 25.4 | element 4 |
| 11 | -1040.592 | 6.5 | 1.757 / 47.8 | element 5 |
| 12 | -27.092 | 0.2 | air |  |
| 13 | -161.527 | 4.5 | 1.883 / 40.8 | element 6 |
| 14 | -34.946 | 0.2 | air |  |
| 15 | 86.504 | 3 | 1.804 / 46.6 | element 7 |
| 16 | 279.227 | 37.71 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.13 | mm | 0.209 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.71 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
