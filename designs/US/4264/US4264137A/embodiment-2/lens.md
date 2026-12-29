# Camera lens, 8 elements, 1 mm

- lens: US4264137A/embodiment-2
- source: US4264137A
- example: Embodiment 2, in text.md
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
| 1 | 1.59211 | 0.1856 | 1.62041 / 60.3 | element 1 |
| 2 | 3.44646 | 0.0046 | air |  |
| 3 | 0.90791 | 0.0696 | 1.6583 / 57.3 | element 2 |
| 4 | 0.38145 | 0.2098 | air |  |
| 5 | 1.08365 | 0.0696 | 1.713 / 53.9 | element 3 |
| 6 | 0.50032 | 0.1132 | air |  |
| 7 | 1.75845 | 0.2251 | 1.7552 / 27.5 | element 4 |
| 8 | 27.907 | 0.007 | air |  |
| 9 | 6.47938 | 0.355 | 1.61659 / 36.6 | element 5 |
| 10 | -0.67563 | 0.0743 | air |  |
| 11 | -1.03258 | 0.2506 | 1.84666 / 23.9 | element 6 |
| 12 | 2.69265 | 0.051 | air |  |
| 13 | -3.14093 | 0.0849 | 1.618 / 63.4 | element 7 |
| 14 | -0.71801 | 0.007 | air |  |
| 15 | -8.39036 | 0.1369 | 1.618 / 63.4 | element 8 |
| 16 | -0.94081 | 1.748376 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
