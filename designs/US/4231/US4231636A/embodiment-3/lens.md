# Camera lens, 3 elements, 1 mm, f/8

- lens: US4231636A/embodiment-3
- source: US4231636A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Variable field curvature lens
system". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/8, with a
half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2062 | 0.0451 | 1.6172 / 54 | element 1 |
| 2 | -4.545 | 0.0228 | air |  |
| 3 | -0.7751 | 0.0177 | 1.6206 / 38.3 | element 2 |
| 4 | 0.2014 | 0.0925 | air |  |
| 5 | 1.2638 | 0.0462 | 1.6172 / 54 | element 3 |
| 6 | -0.7462 | 0.819474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
