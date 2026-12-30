# Camera lens, 5 elements, 1 mm

- lens: US4464024A/example-4
- source: US4464024A
- example: Example 4, in text.md
- type: camera lens
- elements: 5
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

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system for microfilm". It has 5
elements with spherical surfaces only. The focal length is 1 mm.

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
| 1 | 0.39886 | 0.0862 | 1.72 / 43.7 | element 1 |
| 2 | -30.83273 | 0.0402 | air |  |
| 3 | -0.8474 | 0.0375 | 1.72825 / 28.5 | element 2 |
| 4 | 0.43679 | 0.0933 | air |  |
| 5 | -1.2216 | 0.1215 | 1.72 / 50.2 | element 3 |
| 6 | -0.46499 | 0.0055 | air |  |
| 7 | 0.81632 | 0.1141 | 1.713 / 53.9 | element 4 |
| 8 | 22.60417 | 0.14 | air |  |
| 9 | -15.74723 | 0.0513 | 1.57501 / 41.5 | element 5 |
| 10 | 0.88025 | 0.552128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
