# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4759619A/embodiment-3
- source: US4759619A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system with a rear focusing unit". It has 8 elements with spherical surfaces only. The focal
length is 100 mm at f/2.8, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.172 | 12.602 | 1.713 / 53.93 | element 1 |
| 2 | 491.236 | 0.487 | air |  |
| 3 | 108.239 | 4.472 | 1.51112 / 60.5 | element 2 |
| 4 | 63.712 | 46.748 | air |  |
| 5 | 211.394 | 4.473 | 1.5168 / 64.2 | element 3 |
| 6 | 45.182 | 24.39 | air |  |
| 7 | 177.731 | 41.87 | 1.77551 / 37.9 | element 4 |
| 8 | -379.485 | 14.413 | air |  |
| 9 | 680.549 | 8.25 | 1.741 / 52.67 | element 5 |
| 10 | -138.38 | 7.962 | air |  |
| 11 | -136.141 | 10.586 | 1.80518 / 25.4 | element 6 |
| 12 | 193.959 | 6.504 | air |  |
| 13 | -126.253 | 8.13 | 1.62135 / 61.28 | element 7 |
| 14 | -68.525 | 0.487 | air |  |
| 15 | 2278.007 | 12.195 | 1.6405 / 60.08 | element 8 |
| 16 | -97.515 | 150.395637 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
