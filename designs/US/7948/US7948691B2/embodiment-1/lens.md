# Telephoto lens, 15 elements, 390.06 mm, f/2.9

- lens: US7948691B2/embodiment-1
- source: US7948691B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 15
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
including the same". It has 15 elements with spherical surfaces only. The focal length is 390.06 mm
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
| 1 | 251.287 | 16.4 | 1.48749 / 70.4 | element 1 |
| 2 | -569.439 | 47.74 | air |  |
| 3 | 134.398 | 21.28 | 1.43387 / 95.1 | element 2 |
| 4 | -239.479 | 0.24 | air |  |
| 5 | -237.555 | 4 | 1.6134 / 44.3 | element 3 |
| 6 | 178.77 | 17.18 | air |  |
| 7 | 76.688 | 14.2 | 1.43387 / 95.1 | element 4 |
| 8 | 318.525 | 1.03 | air |  |
| 9 | 60.263 | 6 | 1.51633 / 64.1 | element 5 |
| 10 | 47.352 | 22.04 | air |  |
| 11 | -1630.821 | 4 | 1.92286 / 18.9 | element 6 |
| 12 | -301.81 | 3.2 | 1.65412 / 39.7 | element 7 |
| 13 | 149.471 | 45.57 | air |  |
| 14 | infinity | 8.36 | air | stop |
| 15 | 327.772 | 2.18 | 1.72047 / 34.7 | element 8 |
| 16 | 40.638 | 10.87 | 1.72916 / 54.7 | element 9 |
| 17 | -927.465 | 10.02 | air |  |
| 18 | 103.249 | 5.93 | 1.84666 / 23.8 | element 10 |
| 19 | -133.81 | 1.71 | 1.713 / 53.9 | element 11 |
| 20 | 45.777 | 5.62 | air |  |
| 21 | -155.221 | 1.67 | 1.883 / 40.8 | element 12 |
| 22 | 121.068 | 6.32 | air |  |
| 23 | 137.098 | 3.35 | 1.7495 / 35.3 | element 13 |
| 24 | -256.865 | 5.53 | air |  |
| 25 | 85.03 | 7.34 | 1.65412 / 39.7 | element 14 |
| 26 | -133.787 | 2 | 1.92286 / 18.9 | element 15 |
| 27 | -3193.452 | 21.53 | air |  |
| 28 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 29 | infinity | 67.583365 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390.06 | mm | 1.56 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 67.53 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
