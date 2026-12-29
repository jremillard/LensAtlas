# Endoscope objective, 6 elements, 1 mm, f/3.1

- lens: US4674844A/embodiment-15
- source: US4674844A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.1
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.1, with a
half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1833 | 0.3782 | 1.883 / 40.78 | element 1 |
| 2 | 0.8334 | 1.7146 | air |  |
| 3 | 2.43 | 0.7182 | 1.713 / 53.84 | element 2 |
| 4 | -2.2325 | 0.025 | air |  |
| 5 | infinity | 0.0546 | air | stop |
| 6 | 7.1362 | 0.5463 | 1.51633 / 64.15 | element 3 |
| 7 | -0.7591 | 0.2185 | 1.80518 / 25.43 | element 4 |
| 8 | -1.293 | 0.0672 | air |  |
| 9 | infinity | 0.1092 | 1.53172 / 48.9 |  |
| 10 | infinity | 0.302 | air |  |
| 11 | -0.888 | 0.2731 | 1.72825 / 28.46 | element 5 |
| 12 | -1.1927 | 0.0546 | air |  |
| 13 | 10.5247 | 0.5295 | 1.51633 / 64.15 | element 6 |
| 14 | 117.0536 | 0.7564 | air |  |
| 15 | infinity | 0.3782 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.095431 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.2 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
