# Camera lens, 9 elements, 1 mm, f/2

- lens: US4708445A/embodiment-5
- source: US4708445A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.8
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio photographic lens
system". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a
half field of 22.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 2.41605 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9538 | 0.0393 | 1.68893 / 31.08 | element 1 |
| 2 | 0.6422 | 0.0447 | air |  |
| 3 | 7.2925 | 0.063 | 1.713 / 53.84 | element 2 |
| 4 | -1.4902 | 0.0019 | air |  |
| 5 | 0.4926 | 0.1262 | 1.7725 / 49.66 | element 3 |
| 6 | 1.004 | 0.0276 | air |  |
| 7 | -14.2218 | 0.022 | 1.58144 / 40.75 | element 4 |
| 8 | 0.579 | 0.2027 | air |  |
| 9 | -0.344 | 0.0214 | 1.6825 / 44.65 | element 5 |
| 10 | -0.7648 | 0.1066 | 1.72 / 41.98 | element 6 |
| 11 | -0.4948 | 0.0019 | air |  |
| 12 | -0.8132 | 0.0441 | 1.7725 / 49.66 | element 7 |
| 13 | -0.4937 | 0.0019 | air |  |
| 14 | 2.0835 | 0.0778 | 1.7725 / 49.66 | element 8 |
| 15 | -0.6346 | 0.0097 | air |  |
| 16 | -0.5772 | 0.0253 | 1.7552 / 27.51 | element 9 |
| 17 | -3.3894 | 1.31847 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
