# Camera lens, 6 elements, 100 mm, f/4.5

- lens: US4273424A/embodiment-2
- source: US4273424A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 16.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Mamiya Koki Kabushiki Kaisha (Mamiya Camera Co., Ltd.) from the patent "Variable
aberration lens system". It has 6 elements with spherical surfaces only. The focal length is 100 mm
at f/4.5, with a half field of 16.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.723 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.109 | 10 | 1.72 / 50.2 | element 1 |
| 2 | -44.007 | 2.667 | 1.51633 / 64.1 | element 2 |
| 3 | 237.148 | 2.721 | air |  |
| 4 | -53.982 | 2.271 | 1.68893 / 31.1 | element 3 |
| 5 | 9.811 | 8.207 | 1.6727 / 32.1 | element 4 |
| 6 | 34.12 | 8.264 | air |  |
| 7 | 72.784 | 10.601 | 1.72 / 50.2 | element 5 |
| 8 | -21.306 | 1.287 | air |  |
| 9 | -20.602 | 2 | 1.72 / 50.2 | element 6 |
| 10 | -82.893 | 68.918788 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
