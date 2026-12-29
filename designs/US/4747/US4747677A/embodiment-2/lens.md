# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4747677A/embodiment-2
- source: US4747677A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system having aberrations corrected
at near distance focusing". It has 5 elements with spherical surfaces only. The focal length is 1 mm
at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4554 | 0.0648 | 1.497 / 81.6 | element 1 |
| 2 | -0.8199 | 0.0383 | air |  |
| 3 | -0.601 | 0.0221 | 1.7995 / 42.2 | element 2 |
| 4 | 1.9918 | 0.0094 | air |  |
| 5 | 0.3461 | 0.053 | 1.497 / 81.6 | element 3 |
| 6 | -2.1432 | 0.2945 | air |  |
| 7 | -0.2528 | 0.0118 | 1.4983 / 65 | element 4 |
| 8 | 0.2091 | 0.0471 | air |  |
| 9 | 0.3721 | 0.0177 | 1.6141 / 55 | element 5 |
| 10 | -0.5505 | 0.348693 | air | to the image |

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
