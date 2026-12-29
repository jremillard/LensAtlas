# Camera lens, 7 elements, 1 mm, f/2.8

- lens: US4464023A/embodiment-3
- source: US4464023A
- example: Embodiment 3, in text.md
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
| 1 | 0.8599 | 0.0666 | 1.60311 / 60.7 | element 1 |
| 2 | -9.527 | 0.0029 | air |  |
| 3 | 0.3506 | 0.0503 | 1.713 / 53.8 | element 2 |
| 4 | 0.6451 | 0.0203 | air |  |
| 5 | 2.5734 | 0.0484 | 1.60717 / 40.3 | element 3 |
| 6 | 0.2974 | 0.1159 | air |  |
| 7 | -0.2917 | 0.0156 | 1.62588 / 35.7 | element 4 |
| 8 | -8.973 | 0.0667 | 1.691 / 54.8 | element 5 |
| 9 | -0.3475 | 0.0029 | air |  |
| 10 | 4.1448 | 0.0557 | 1.7725 / 49.6 | element 6 |
| 11 | -0.8778 | 0.0577 | air |  |
| 12 | -3.8759 | 0.031 | 1.51633 / 64.1 | element 7 |
| 13 | 3.8759 | 0.712319 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
