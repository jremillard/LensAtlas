# Camera lens, 10 elements, 1 mm, f/2.05

- lens: US5754345A/embodiment-9
- source: US5754345A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.05
- half_field_deg: 39.5
- wavelength_um: 0.365
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle imaging lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/2.05, with a half field of 39.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.365 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.448 | 0.354 | 1.4745 | element 1 |
| 2 | 1.362 | 0.774 | air |  |
| 3 | -67.69 | 0.283 | 1.4745 | element 2 |
| 4 | 1.499 | 0.496 | air |  |
| 5 | -4.428 | 0.701 | 1.4745 | element 3 |
| 6 | -2.219 | 0.625 | air |  |
| 7 | 6.153 | 0.481 | 1.4745 | element 4 |
| 8 | -2.065 | 1.293 | air |  |
| 9 | -1.476 | 0.142 | 1.4745 | element 5 |
| 10 | -7.337 | 0.115 | air |  |
| 11 | 2.745 | 0.608 | 1.4449 | element 6 |
| 12 | -0.948 | 0.038 | air |  |
| 13 | -0.834 | 0.156 | 1.4745 | element 7 |
| 14 | 1.524 | 0.068 | air |  |
| 15 | 4.915 | 0.495 | 1.4449 | element 8 |
| 16 | -1.248 | 0.014 | air |  |
| 17 | 2.308 | 0.531 | 1.4449 | element 9 |
| 18 | -1.195 | 0.15 | air |  |
| 19 | -1.173 | 0.142 | 1.4745 | element 10 |
| 20 | -2.432 | 0.2 | air |  |
| 21 | infinity | 0.1 | 1.4745 |  |
| 22 | infinity | 1.273404 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
