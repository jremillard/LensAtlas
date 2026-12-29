# Camera lens, 8 elements, 1 mm

- lens: US4264137A/embodiment-1
- source: US4264137A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact retrofocus type lens system". It
has 8 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.60845 | 0.1865 | 1.56873 / 63.2 | element 1 |
| 2 | 4.18103 | 0.0056 | air |  |
| 3 | 0.96881 | 0.0699 | 1.691 / 54.8 | element 2 |
| 4 | 0.42106 | 0.1865 | air |  |
| 5 | 1.21657 | 0.0699 | 1.691 / 54.8 | element 3 |
| 6 | 0.43682 | 0.1259 | air |  |
| 7 | 1.69992 | 0.1072 | 1.80518 / 25.4 | element 4 |
| 8 | 4.66243 | 0.0056 | air |  |
| 9 | 1.6167 | 0.5129 | 1.59551 / 39.2 | element 5 |
| 10 | -0.70561 | 0.0769 | air |  |
| 11 | -1.11446 | 0.2191 | 1.84666 / 23.9 | element 6 |
| 12 | 2.97617 | 0.0326 | air |  |
| 13 | -2.11409 | 0.0932 | 1.617 / 62.8 | element 7 |
| 14 | -0.66761 | 0.0056 | air |  |
| 15 | -9.75334 | 0.0932 | 1.617 / 62.8 | element 8 |
| 16 | -0.98634 | 1.737414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
