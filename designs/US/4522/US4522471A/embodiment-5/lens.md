# Camera lens, 3 elements, 100 mm

- lens: US4522471A/embodiment-5
- source: US4522471A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Adapter lens system for use with
photographic cameras". It has 3 elements with spherical surfaces only. The focal length is 100 mm.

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
| 1 | infinity | 8.4222 | air |  |
| 2 | 35.9119 | 5.0533 | 1.58144 / 40.75 | element 1 |
| 3 | 189.9936 | 6.7377 | air |  |
| 4 | -60.6219 | 3.3689 | 1.6668 / 33.04 | element 2 |
| 5 | 34.5753 | 7.58 | air |  |
| 6 | 71.9651 | 6.7377 | 1.62041 / 60.27 | element 3 |
| 7 | -41.5271 | 2.5267 | air |  |
| 8 | infinity | 23.5821 | 1.51633 / 64.15 |  |
| 9 | infinity | 78.37746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 75.25 | mm | 0.602 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 96.455 | mm | 0.386 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
