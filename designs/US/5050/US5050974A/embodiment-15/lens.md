# Endoscope objective, 6 elements, 1 mm, f/6.8

- lens: US5050974A/embodiment-15
- source: US5050974A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.8
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/6.8, with a half field
of 66.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.501 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2939 | 1.883 / 40.78 | element 1 |
| 2 | 0.5526 | 0.2939 | air |  |
| 3 | 10.556 | 0.2352 | 1.84666 / 23.78 | element 2 |
| 4 | -1.355 | 0.1451 | air |  |
| 5 | infinity | 0.6146 | air | stop |
| 6 | -2.7945 | 0.459 | 1.6228 / 57.06 | element 3 |
| 7 | -1.1248 | 0.0588 | air |  |
| 8 | 10.0688 | 0.8628 | 1.51633 / 64.15 | element 4 |
| 9 | -0.9345 | 0.1293 | 1.84666 / 23.78 | element 5 |
| 10 | -2.6316 | 0.1047 | air |  |
| 11 | 2.2906 | 0.6761 | 1.6968 / 55.52 | element 6 |
| 12 | infinity | 0.0176 | air |  |
| 13 | infinity | 0.2352 | 1.51633 / 64.15 |  |
| 14 | infinity | 0.0176 | air |  |
| 15 | infinity | 0.6467 | 1.52 / 74 |  |
| 16 | infinity | 0.3527 | air |  |
| 17 | infinity | 0.8818 | 1.54869 / 45.55 |  |
| 18 | infinity | 0.2352 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.159843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| ih | image height of the chief ray, magnitude | 66.501 deg | 0.97 | mm | 0.0194 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
