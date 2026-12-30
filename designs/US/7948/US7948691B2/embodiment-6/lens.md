# Telephoto lens, 15 elements, 585.79 mm, f/4.12

- lens: US7948691B2/embodiment-6
- source: US7948691B2
- example: Embodiment 6, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 585.79
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical device
including the same". It has 15 elements with spherical surfaces only. The focal length is 585.79 mm
at f/4.12, with a half field of 2.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 286.629 | 16.2 | 1.48749 / 70.2 | element 1 |
| 2 | -880.98 | 65.94 | air |  |
| 3 | 161.292 | 15.8 | 1.43387 / 95.1 | element 2 |
| 4 | -824.201 | 1.11 | air |  |
| 5 | -528.597 | 4 | 1.7495 / 35.3 | element 3 |
| 6 | 235.619 | 59.99 | air |  |
| 7 | 100.762 | 13.8 | 1.43387 / 95.1 | element 4 |
| 8 | 2169.151 | 0.91 | air |  |
| 9 | 72.216 | 6 | 1.51633 / 64.1 | element 5 |
| 10 | 58.679 | 64.97 | air |  |
| 11 | 684.025 | 3 | 1.92286 / 18.9 | element 6 |
| 12 | -443.346 | 2.7 | 1.7495 / 35.3 | element 7 |
| 13 | 127.036 | 41.45 | air |  |
| 14 | infinity | 4.4 | air | stop |
| 15 | 130.503 | 3.76 | 1.8061 / 33.3 | element 8 |
| 16 | 75.938 | 6.53 | 1.60311 / 60.6 | element 9 |
| 17 | -599.947 | 2.52 | air |  |
| 18 | 70.907 | 4.88 | 1.84666 / 23.8 | element 10 |
| 19 | -121.453 | 2.68 | 1.72916 / 54.7 | element 11 |
| 20 | 44.211 | 3.54 | air |  |
| 21 | -102.891 | 1.5 | 1.804 / 46.6 | element 12 |
| 22 | 105.801 | 1.98 | air |  |
| 23 | 71.196 | 2.88 | 1.78472 / 25.7 | element 13 |
| 24 | 413.138 | 28.03 | air |  |
| 25 | 247.878 | 5.79 | 1.7495 / 35.3 | element 14 |
| 26 | -39.66 | 1.8 | 1.92286 / 18.9 | element 15 |
| 27 | -257.888 | 26.16 | air |  |
| 28 | infinity | 2.63 | 1.51633 / 64.1 |  |
| 29 | infinity | 76.420392 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585.79 | mm | 2.34 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 76.44 | mm | 0.306 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
