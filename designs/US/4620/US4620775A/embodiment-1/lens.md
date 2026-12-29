# Camera lens, 3 elements, 100 mm, f/8

- lens: US4620775A/embodiment-1
- source: US4620775A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Front-diaphragm wide angle lens". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/8, with a half field of 32.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.645 | 6.31 | 1.834 / 37.3 | element 1 |
| 2 | -124.113 | 2.44 | air |  |
| 3 | -40.401 | 3.15 | 1.72825 / 28.3 | element 2 |
| 4 | 59.469 | 3.15 | air |  |
| 5 | -57.002 | 8.83 | 1.7725 / 49.6 | element 3 |
| 6 | -29.455 | 95.475706 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
