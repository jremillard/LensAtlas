# Telephoto lens, 16 elements, 390.06 mm, f/2.9

- lens: US7948691B2/embodiment-3
- source: US7948691B2
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 390.06
- f_number: 2.9
- half_field_deg: 3.17
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical device
including the same". It has 16 elements with spherical surfaces only. The focal length is 390.06 mm
at f/2.9, with a half field of 3.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.11 | 17.35 | 1.48749 / 70.4 | element 1 |
| 2 | -558.109 | 51.15 | air |  |
| 3 | 131.64 | 20.12 | 1.43387 / 95.1 | element 2 |
| 4 | -260.094 | 0.22 | air |  |
| 5 | -254.979 | 4 | 1.65412 / 39.7 | element 3 |
| 6 | 226.567 | 20.15 | air |  |
| 7 | 69.726 | 14.2 | 1.43387 / 95.1 | element 4 |
| 8 | 210.857 | 1.03 | air |  |
| 9 | 65.119 | 6 | 1.51633 / 64.1 | element 5 |
| 10 | 46.496 | 20.21 | air |  |
| 11 | -2436.427 | 2 | 1.8448 / 24.9 | element 6 |
| 12 | 177.579 | 2.59 | air |  |
| 13 | 1091.298 | 4 | 1.92286 / 18.9 | element 7 |
| 14 | -207.015 | 2 | 1.65412 / 39.7 | element 8 |
| 15 | 393.677 | 43.82 | air |  |
| 16 | infinity | 10.26 | air | stop |
| 17 | 325.034 | 2.18 | 1.7495 / 35.3 | element 9 |
| 18 | 47.631 | 7.74 | 1.72916 / 54.7 | element 10 |
| 19 | -282.501 | 5.87 | air |  |
| 20 | 88.239 | 5.26 | 1.84666 / 23.8 | element 11 |
| 21 | -142.51 | 1.71 | 1.713 / 53.9 | element 12 |
| 22 | 46.34 | 5.01 | air |  |
| 23 | -193.013 | 1.67 | 1.883 / 40.8 | element 13 |
| 24 | 85.178 | 7.35 | air |  |
| 25 | 105.584 | 5.03 | 1.7495 / 35.3 | element 14 |
| 26 | -315.066 | 4.43 | air |  |
| 27 | 73.759 | 6.73 | 1.65412 / 39.7 | element 15 |
| 28 | -153.022 | 2 | 1.92286 / 18.9 | element 16 |
| 29 | 351.555 | 18.75 | air |  |
| 30 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 31 | infinity | 67.373283 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.06 | mm | 1.56 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 67.37 | mm | 0.269 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
