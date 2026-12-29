# Camera lens, 10 elements, 1 mm, f/4.5

- lens: US4231636A/embodiment-2
- source: US4231636A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Variable field curvature lens
system". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/4.5, with a
half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2951 | 0.0619 | 1.8052 / 25.4 | element 1 |
| 2 | 0.8635 | 0.0813 | air |  |
| 3 | 0.905 | 0.3081 | 1.67 / 57.1 | element 2 |
| 4 | infinity | 0.0452 | air |  |
| 5 | -11.9533 | 0.0465 | 1.717 / 48.1 | element 3 |
| 6 | 0.5006 | 0.1613 | air |  |
| 7 | -0.958 | 0.0387 | 1.7212 / 38 | element 4 |
| 8 | 11.836 | 0.0039 | air |  |
| 9 | 1.177 | 0.0774 | 1.8052 / 25.4 | element 5 |
| 10 | -2.833 | 0.5866 | air |  |
| 11 | 0.7287 | 0.0387 | 1.7212 / 38 | element 6 |
| 12 | 0.5445 | 0.0126 | air |  |
| 13 | 0.8256 | 0.0665 | 1.6779 / 55.4 | element 7 |
| 14 | 11.3668 | 0.584 | air |  |
| 15 | 0.8782 | 0.0993 | 1.6779 / 55.4 | element 8 |
| 16 | -0.9042 | 0.0954 | air |  |
| 17 | -0.6783 | 0.0672 | 1.7618 / 26.6 | element 9 |
| 18 | 0.9656 | 0.0972 | air |  |
| 19 | 6.7646 | 0.0848 | 1.7545 / 32.8 | element 10 |
| 20 | -0.9498 | 1.18385 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
