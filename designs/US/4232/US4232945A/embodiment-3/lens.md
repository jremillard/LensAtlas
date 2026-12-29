# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4232945A/embodiment-3
- source: US4232945A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic camera lens system having a
short total length". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/2.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3467 | 0.0483 | 1.7725 / 49.6 | element 1 |
| 2 | 0.4685 | 0.0033 | air |  |
| 3 | 0.3674 | 0.0623 | 1.72916 / 54.7 | element 2 |
| 4 | 0.8693 | 0.0229 | air |  |
| 5 | -3.7715 | 0.0307 | 1.6668 / 33 | element 3 |
| 6 | 0.2767 | 0.0565 | air |  |
| 7 | 0.9024 | 0.0863 | 1.72916 / 54.7 | element 4 |
| 8 | -0.3695 | 0.02 | 1.51112 / 60.5 | element 5 |
| 9 | -4.0819 | 0.747551 | air | to the image |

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
- Aperture: the text gives F/2.8 for the lenses of this invention, not for this table alone.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
