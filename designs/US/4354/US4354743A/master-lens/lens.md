# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4354743A/master-lens
- source: US4354743A
- example: Master lens, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Attachment lens system". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 18.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.38449 | 0.03916 | 1.64 / 60.09 | element 1 |
| 2 | 1.49949 | 0.0007459 | air |  |
| 3 | 0.3463 | 0.0317 | 1.61375 / 56.36 | element 2 |
| 4 | 0.59655 | 0.002461 | air |  |
| 5 | 0.37459 | 0.06377 | 1.70154 / 41.1 | element 3 |
| 6 | 0.46176 | 0.02596 | air |  |
| 7 | 0.96796 | 0.04087 | 1.7847 / 26.22 | element 4 |
| 8 | 0.19559 | 0.2756 | air |  |
| 9 | 0.6431 | 0.01499 | 1.80518 / 25.43 | element 5 |
| 10 | 1.86616 | 0.436323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Master lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
