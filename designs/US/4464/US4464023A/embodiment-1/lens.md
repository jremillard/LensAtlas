# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4464023A/embodiment-1
- source: US4464023A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture objective". It has
7 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0374 | 0.0441 | 1.60311 / 60.7 | element 1 |
| 2 | -3.1766 | 0.0029 | air |  |
| 3 | 0.3886 | 0.0509 | 1.6968 / 55.5 | element 2 |
| 4 | 0.8124 | 0.0292 | air |  |
| 5 | 11.6038 | 0.0783 | 1.59551 / 39.2 | element 3 |
| 6 | 0.3103 | 0.1105 | air |  |
| 7 | -0.3637 | 0.0198 | 1.5927 / 35.3 | element 4 |
| 8 | 2.8878 | 0.0768 | 1.6968 / 55.5 | element 5 |
| 9 | -0.5946 | 0.0029 | air |  |
| 10 | -4.8265 | 0.0438 | 1.7725 / 49.6 | element 6 |
| 11 | -0.5267 | 0.0399 | air |  |
| 12 | -0.5765 | 0.0297 | 1.51633 / 64.1 | element 7 |
| 13 | -0.6648 | 0.728921 | air | to the image |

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
