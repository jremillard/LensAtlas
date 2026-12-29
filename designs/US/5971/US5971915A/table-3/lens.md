# Endoscope objective, 5 elements, 1 mm

- lens: US5971915A/table-3
- source: US5971915A
- example: Table 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Stereoscopic endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.021 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.461 | 1.883 / 40.9 | element 1 |
| 2 | 0.787 | 1.427 | air |  |
| 3 | 2.237 | 2.219 | 1.8052 / 25.4 | element 2 |
| 4 | infinity | 0.042 | air |  |
| 5 | infinity | 2.556 | 1.713 / 53.9 | element 3 |
| 6 | -6.97 | 0.167 | air |  |
| 7 | -7.654 | 1.087 | 1.6204 / 60.3 | element 4 |
| 8 | -0.913 | 0.337 | 1.8052 / 25.4 | element 5 |
| 9 | -1.516 | 0.589 | air |  |
| 10 | infinity | 3.958 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.113768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is behind the second lens.
