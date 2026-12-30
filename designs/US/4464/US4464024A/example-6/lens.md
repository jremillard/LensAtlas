# Camera lens, 5 elements, 1 mm

- lens: US4464024A/example-6
- source: US4464024A
- example: Example 6, in text.md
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
| 1 | 0.38588 | 0.0786 | 1.72 / 43.7 | element 1 |
| 2 | -15.29955 | 0.0433 | air |  |
| 3 | -0.8275 | 0.036 | 1.72825 / 28.5 | element 2 |
| 4 | 0.42136 | 0.097 | air |  |
| 5 | -1.11874 | 0.1151 | 1.6935 / 50.3 | element 3 |
| 6 | -0.4436 | 0.0053 | air |  |
| 7 | 0.83289 | 0.1236 | 1.713 / 53.8 | element 4 |
| 8 | 31.48229 | 0.1426 | air |  |
| 9 | -2.14226 | 0.0493 | 1.57501 / 41.5 | element 5 |
| 10 | 1.43408 | 0.54117 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
