# Endoscope objective, 5 elements, 1 mm, f/5.88

- lens: US5050974A/embodiment-3
- source: US5050974A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.88
- half_field_deg: 48.45
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/5.88, with a half
field of 48.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.451 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2496 | 1.883 / 40.78 | element 1 |
| 2 | 1.1373 | 0.3145 | air |  |
| 3 | infinity | 2.5062 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.0999 | air | stop |
| 5 | 2.2247 | 0.3645 | 1.72916 / 54.68 | element 2 |
| 6 | -2.2247 | 0.0999 | air |  |
| 7 | infinity | 0.7489 | 1.52 / 74 |  |
| 8 | infinity | 0.699 | air |  |
| 9 | infinity | 0.649 | 1.51633 / 64.15 | element 3 |
| 10 | -0.8562 | 0.2496 | 1.84666 / 23.78 | element 4 |
| 11 | -2.2676 | 0.2496 | air |  |
| 12 | 2.4094 | 0.5392 | 1.72916 / 54.68 | element 5 |
| 13 | infinity | 0.7489 | 1.54869 / 45.55 |  |
| 14 | infinity | 0.1997 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.142459 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 48.451 deg | 0.8238 | mm | 0.0165 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
