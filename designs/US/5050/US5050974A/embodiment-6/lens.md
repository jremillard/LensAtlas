# Endoscope objective, 7 elements, 1 mm, f/5.39

- lens: US5050974A/embodiment-6
- source: US5050974A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.39
- half_field_deg: 57.09
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.39, with a half
field of 57.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.095 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2501 | 1.883 / 40.78 | element 1 |
| 2 | 0.7277 | 0.2339 | air |  |
| 3 | 4.3359 | 0.4153 | 1.84666 / 23.78 | element 2 |
| 4 | -1.4744 | 0.1366 | air |  |
| 5 | infinity | 0.0362 | air | stop |
| 6 | -0.9343 | 0.3474 | 1.51633 / 64.15 | element 3 |
| 7 | -0.4485 | 0.2293 | 1.84666 / 23.78 | element 4 |
| 8 | -0.7496 | 0.0556 | air |  |
| 9 | 9.6712 | 0.4725 | 1.6583 / 57.33 | element 5 |
| 10 | -1.5915 | 0.0556 | air |  |
| 11 | infinity | 0.3891 | 1.52 / 74 |  |
| 12 | infinity | 0.3335 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4169 | air |  |
| 14 | -1.007 | 0.2628 | 1.84666 / 23.78 | element 6 |
| 15 | -1.3897 | 0.2501 | air |  |
| 16 | 2.4619 | 0.4558 | 1.7725 / 49.66 | element 7 |
| 17 | infinity | 0.8338 | 1.54814 / 45.78 |  |
| 18 | infinity | 0.2223 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.143846 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 57.095 deg | 0.917 | mm | 0.0183 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
