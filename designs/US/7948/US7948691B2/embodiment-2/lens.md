# Telephoto lens, 15 elements, 390.09 mm, f/2.9

- lens: US7948691B2/embodiment-2
- source: US7948691B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 390.09
- f_number: 2.9
- half_field_deg: 3.17
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical device
including the same". It has 15 elements with spherical surfaces only. The focal length is 390.09 mm
at f/2.9, with a half field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270.27 | 14.5 | 1.48749 / 70.4 | element 1 |
| 2 | -835.232 | 31.14 | air |  |
| 3 | 138.907 | 20.35 | 1.43387 / 95.1 | element 2 |
| 4 | -523.327 | 0.19 | air |  |
| 5 | -499.366 | 4.3 | 1.72047 / 34.7 | element 3 |
| 6 | 310.896 | 27.04 | air |  |
| 7 | 96.687 | 14.92 | 1.43387 / 95.1 | element 4 |
| 8 | 664.543 | 0.24 | air |  |
| 9 | 63.598 | 6 | 1.51633 / 64.1 | element 5 |
| 10 | 51.493 | 24.99 | air |  |
| 11 | 461.177 | 5.35 | 1.80809 / 22.8 | element 6 |
| 12 | -178.181 | 3.2 | 1.834 / 37.2 | element 7 |
| 13 | 117.578 | 73.69 | air |  |
| 14 | infinity | 10.03 | air | stop |
| 15 | 285.718 | 7.19 | 1.72916 / 54.7 | element 8 |
| 16 | -69.727 | 2.18 | 1.84666 / 23.8 | element 9 |
| 17 | -247.741 | 0.84 | air |  |
| 18 | 81.104 | 5.31 | 1.84666 / 23.8 | element 10 |
| 19 | -151.144 | 2 | 1.6968 / 55.5 | element 11 |
| 20 | 41.763 | 5.33 | air |  |
| 21 | -163.217 | 1.7 | 1.883 / 40.8 | element 12 |
| 22 | 95.192 | 2.18 | air |  |
| 23 | 93.284 | 5.74 | 1.834 / 37.2 | element 13 |
| 24 | -356.898 | 8.32 | air |  |
| 25 | 63.599 | 9.04 | 1.7495 / 35.3 | element 14 |
| 26 | -95.263 | 1.87 | 1.80809 / 22.8 | element 15 |
| 27 | 101.811 | 11.05 | air |  |
| 28 | infinity | 2.2 | 1.48749 / 70.2 |  |
| 29 | infinity | 66.749306 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.09 | mm | 1.56 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 66.79 | mm | 0.267 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
