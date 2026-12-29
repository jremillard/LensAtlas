# Camera lens, 7 elements, 3.54 mm, f/1.4

- lens: US5625497A/table-4
- source: US5625497A
- example: Table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 1.4
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type standard lens
and wide angle lens". It has 7 elements with spherical surfaces only. The focal length is 3.54 mm at
f/1.4, with a half field of 42.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.342 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 4.161 | 2.83 | air |  |
| 3 | 45.985 | 0.7 | 1.65844 / 50.9 | element 2 |
| 4 | 5.83 | 1.44 | air |  |
| 5 | 76.11 | 1.99 | 1.83481 / 42.7 | element 3 |
| 6 | -9.6 | 1.1 | air |  |
| 7 | 9.066 | 2.31 | 1.7725 / 49.6 | element 4 |
| 8 | -10.447 | 0.7 | air |  |
| 9 | infinity | 1.82 | air | stop in the patent, stop |
| 10 | -5.31 | 0.7 | 1.84666 / 23.8 | 9 in the patent, element 5 |
| 11 | 6.564 | 0.28 | air | 10 in the patent |
| 12 | 24.75 | 2.19 | 1.7725 / 49.6 | 11 in the patent, element 6 |
| 13 | -5.31 | 0.1 | air | 12 in the patent |
| 14 | 10.77 | 2.41 | 1.7725 / 49.6 | 13 in the patent, element 7 |
| 15 | -17.646 | 3.22 | air | 14 in the patent |
| 16 | infinity | 1.29 | 1.51633 / 64.1 | 15 in the patent |
| 17 | infinity | -0.005772 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | lens table of Table 4 in text.md |
| ih | image height of the chief ray, magnitude | 42.8 deg | 3 | mm | 0.06 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
