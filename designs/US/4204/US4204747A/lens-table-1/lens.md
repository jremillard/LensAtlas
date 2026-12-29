# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4204747A/lens-table-1
- source: US4204747A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Method of focussing in a photographic
lens system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.982 | 7.28 | 1.788 / 47.43 | element 1 |
| 2 | 56.591 | 3.06 | air |  |
| 3 | -274.666 | 2.91 | 1.78472 / 25.71 | element 2 |
| 4 | 53.688 | 4.94 | air |  |
| 5 | 44.984 | 3.35 | 1.8044 / 39.62 | element 3 |
| 6 | 27.037 | 10.69 | 1.72 / 46.03 | element 4 |
| 7 | -184.131 | 15.89 | air |  |
| 8 | -18.306 | 2.91 | 1.804 / 46.57 | element 5 |
| 9 | -32.209 | 2.95 | air |  |
| 10 | -186.613 | 4.95 | 1.7495 / 35.27 | element 6 |
| 11 | -83.827 | 39.780183 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.788 | mm | 0.159 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- The rule for focusing: d4 = 4.94 + 29 β and d7 = 15.89 - 29 β for the magnification β.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
