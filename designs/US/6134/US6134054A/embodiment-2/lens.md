# Camera lens, 4 elements, 780.21 mm, f/10.4

- lens: US6134054A/embodiment-2
- source: US6134054A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 780.21
- f_number: 10.4
- half_field_deg: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Monochromatic image forming
optical system and monochromatic filtering optical system". It has 4 elements with spherical
surfaces only. The focal length is 780.21 mm at f/10.4, with a half field of 0.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.5 | 11 | 1.56883 / 56.3 | element 1 |
| 2 | -231.634 | 0.2 | air |  |
| 3 | -231 | 7.5 | 1.69895 / 30.1 | element 2 |
| 4 | -873.165 | 341.88 | air |  |
| 5 | infinity | 1.5 | 1.51633 / 64.1 | element 3 |
| 6 | 82.63 | 65.7 | air |  |
| 7 | infinity | 25 | 1.51633 / 64.1 |  |
| 8 | infinity | 10 | air |  |
| 9 | infinity | 4.4 | 1.51633 / 64.1 | element 4 |
| 10 | -128.47 | 219.184922 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 780.21 | mm | 3.12 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 219.37 | mm | 0.877 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
