# Camera lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-7
- source: US6421189B1
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It has
6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field of
10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.489 | 9.357 | 1.56907 / 71.3 | element 1 |
| 2 | -483.174 | 0.412 | air |  |
| 3 | 49.992 | 6.754 | 1.6968 / 55.5 | element 2 |
| 4 | 126.977 | 1.826 | air |  |
| 5 | 3565.726 | 8 | 1.62588 / 35.7 | element 3 |
| 6 | 32.642 | 9.605 | air |  |
| 7 | infinity | 1.8 | air | stop in the patent, stop |
| 8 | 279.717 | 4.19 | 1.80518 / 25.4 | 7 in the patent, element 4 |
| 9 | -58.566 | 2 | 1.8061 / 33.3 | 8 in the patent, element 5 |
| 10 | 85.7 | 46.338 | air | 9 in the patent |
| 11 | 127.579 | 4.038 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | -274.211 | 95.679381 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 95.68 | mm | 0.383 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The half field is printed as "i0.i", a misprint of 10.1.
