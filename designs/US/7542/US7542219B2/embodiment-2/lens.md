# Camera lens, 6 elements, 68.61 mm, f/2.5

- lens: US7542219B2/embodiment-2
- source: US7542219B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.61
- f_number: 2.5
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Intermediate telephoto lens system". It has 6
elements with spherical surfaces only. The focal length is 68.61 mm at f/2.5, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.851 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.592 | 4.79 | 1.698 / 55.4 | element 1 |
| 2 | 128.8 | 0.1 | air |  |
| 3 | 18.864 | 4.35 | 1.7 / 52.8 | element 2 |
| 4 | 37.575 | 2.43 | air |  |
| 5 | 47.568 | 1.15 | 1.805 / 27.4 | element 3 |
| 6 | 12.953 | 8.56 | air |  |
| 7 | -26.971 | 1 | 1.68621 / 43.1 | element 4 |
| 8 | 467.35 | 2.13 | 1.51 / 57.9 | element 5 |
| 9 | -43.916 | 3.92 | air |  |
| 10 | 126.347 | 2.3 | 1.7495 / 35.3 | element 6 |
| 11 | -49.633 | 37.840764 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.61 | mm | 0.274 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.82 | mm | 0.151 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
