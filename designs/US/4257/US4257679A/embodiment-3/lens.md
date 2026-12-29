# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4257679A/embodiment-3
- source: US4257679A
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 4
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

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.458 | 0.2366 | 1.77861 / 25.71 | element 1 |
| 2 | infinity | 0.0592 | air |  |
| 3 | -1.9571 | 0.1183 | 1.51462 / 64.15 | element 2 |
| 4 | infinity | 0.9227 | air |  |
| 5 | 1.6686 | 0.1775 | 1.77861 / 25.71 | element 3 |
| 6 | -5.3343 | 0.0946 | air |  |
| 7 | 0.4583 | 0.1183 | 1.77861 / 25.71 | element 4 |
| 8 | 0.6306 | 0.38149 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 1.8727 | mm | 0.015 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.8029 | mm | 0.0304 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.6507 | mm | 0.0132 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.6567 | mm | 0.0133 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
