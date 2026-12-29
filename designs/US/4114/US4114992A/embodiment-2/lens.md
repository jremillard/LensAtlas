# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4114992A/embodiment-2
- source: US4114992A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Variant Ernostar type long focus lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.561 | 4.468 | 1.63854 / 55.38 | element 1 |
| 2 | 140.587 | 0.072 | air |  |
| 3 | 35.586 | 2.545 | 1.63854 / 55.38 | element 2 |
| 4 | 56.993 | 0.2 | air |  |
| 5 | 35.36 | 6.407 | 1.6935 / 50.81 | element 3 |
| 6 | 45.215 | 1.723 | air |  |
| 7 | 91.228 | 4.974 | 1.76182 / 26.55 | element 4 |
| 8 | 19.143 | 28.869 | air |  |
| 9 | 58.139 | 3.04 | 1.72825 / 28.46 | element 5 |
| 10 | 144.164 | 41.533996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.535 | mm | 0.166 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
