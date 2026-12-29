# Endoscope objective, 7 elements, 1 mm, f/3.94

- lens: US5050974A/embodiment-1
- source: US5050974A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.94
- half_field_deg: 66.85
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/3.94, with a half
field of 66.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.849 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3045 | 1.883 / 40.78 | element 1 |
| 2 | 0.5725 | 0.2253 | air |  |
| 3 | 2.9842 | 0.3228 | 1.84666 / 23.78 | element 2 |
| 4 | -1.1924 | 0.0609 | air |  |
| 5 | infinity | 0.0609 | air | stop |
| 6 | -1.2314 | 0.1827 | 1.80518 / 25.43 | element 3 |
| 7 | 1.6809 | 0.6395 | 1.51633 / 64.15 | element 4 |
| 8 | -0.7893 | 0.0609 | air |  |
| 9 | 5.5341 | 0.1583 | 1.84666 / 23.78 | element 5 |
| 10 | 1.7381 | 0.8222 | 1.51633 / 64.15 | element 6 |
| 11 | -1.7381 | 0.1279 | air |  |
| 12 | infinity | 0.9135 | 1.52 / 74 |  |
| 13 | infinity | 0.2436 | air |  |
| 14 | 2.24 | 0.7004 | 1.51633 / 64.15 | element 7 |
| 15 | 19.9239 | 0.3045 | air |  |
| 16 | infinity | 1.1389 | 1.54869 / 45.55 |  |
| 17 | infinity | 0.2436 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.148622 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 66.849 deg | 1.0049 | mm | 0.0201 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
