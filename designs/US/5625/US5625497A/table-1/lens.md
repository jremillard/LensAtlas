# Camera lens, 6 elements, 5.27 mm, f/1.4

- lens: US5625497A/table-1
- source: US5625497A
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.27
- f_number: 1.4
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type standard lens
and wide angle lens". It has 6 elements with spherical surfaces only. The focal length is 5.27 mm at
f/1.4, with a half field of 29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1 | 1 | 1.804 / 46.6 | element 1 |
| 2 | 3.894 | 2.28 | air |  |
| 3 | -83.62 | 2.94 | 1.62004 / 36.3 | element 2 |
| 4 | -14.3 | 0.58 | air |  |
| 5 | 8.45 | 2.35 | 1.7725 / 49.6 | element 3 |
| 6 | -10.788 | 0.71 | air |  |
| 7 | infinity | 1.82 | air | stop in the patent, stop |
| 8 | -5.31 | 0.7 | 1.84666 / 23.8 | 7 in the patent, element 4 |
| 9 | 6.564 | 0.28 | air | 8 in the patent |
| 10 | 24.75 | 2.19 | 1.7725 / 49.6 | 9 in the patent, element 5 |
| 11 | -5.31 | 0.1 | air | 10 in the patent |
| 12 | 10.77 | 2.41 | 1.7725 / 49.6 | 11 in the patent, element 6 |
| 13 | -17.646 | 3.22 | air | 12 in the patent |
| 14 | infinity | 1.29 | 1.51633 / 64.1 | 13 in the patent |
| 15 | infinity | -0.000414 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.27 | mm | 0.0211 | printed | lens table of Table 1 in text.md |
| ih | image height of the chief ray, magnitude | 29.2 deg | 3 | mm | 0.06 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
