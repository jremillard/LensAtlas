# Camera lens, 7 elements, 1 mm, f/2

- lens: US4747677A/embodiment-1
- source: US4747677A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system having aberrations corrected
at near distance focusing". It has 7 elements with spherical surfaces only. The focal length is 1 mm
at f/2.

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
| 1 | 0.6477 | 0.078 | 1.617 / 62.8 | element 1 |
| 2 | 3.2938 | 0.004 | air |  |
| 3 | 0.4539 | 0.0562 | 1.497 / 81.6 | element 2 |
| 4 | 0.886 | 0.0064 | air |  |
| 5 | 0.3857 | 0.1116 | 1.6425 / 58.4 | element 3 |
| 6 | 0.4485 | 0.0432 | air |  |
| 7 | 0.7022 | 0.0197 | 1.7552 / 27.5 | element 4 |
| 8 | 0.2314 | 0.2243 | air |  |
| 9 | -0.3745 | 0.0495 | 1.5814 / 40.8 | element 5 |
| 10 | 0.6167 | 0.0777 | 1.744 / 44.7 | element 6 |
| 11 | -0.5743 | 0.0062 | air |  |
| 12 | 1.8142 | 0.0417 | 1.697 / 48.5 | element 7 |
| 13 | -1.1928 | 0.441335 | air | to the image |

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
