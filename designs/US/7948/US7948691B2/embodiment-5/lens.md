# Telephoto lens, 15 elements, 294.99 mm, f/2.9

- lens: US7948691B2/embodiment-5
- source: US7948691B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 294.99
- f_number: 2.9
- half_field_deg: 4.19
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical device
including the same". It has 15 elements with spherical surfaces only. The focal length is 294.99 mm
at f/2.9, with a half field of 4.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.181 | 10.7 | 1.48749 / 70.2 | element 1 |
| 2 | -365.28 | 45 | air |  |
| 3 | 77.2 | 19 | 1.43387 / 95.1 | element 2 |
| 4 | -201.628 | 0.12 | air |  |
| 5 | -211.919 | 3.1 | 1.65412 / 39.7 | element 3 |
| 6 | 185.49 | 0.74 | air |  |
| 7 | 68.27 | 9.5 | 1.43387 / 95.1 | element 4 |
| 8 | 241.309 | 4.51 | air |  |
| 9 | 49.323 | 5 | 1.51633 / 64.1 | element 5 |
| 10 | 36.974 | 18.45 | air |  |
| 11 | -366.928 | 4.05 | 1.92286 / 18.9 | element 6 |
| 12 | -98.774 | 2.4 | 1.7495 / 35.3 | element 7 |
| 13 | 101.913 | 29.58 | air |  |
| 14 | infinity | 5.56 | air | stop |
| 15 | 153.525 | 1.33 | 1.84666 / 23.8 | element 8 |
| 16 | 52.297 | 5.67 | 1.6516 / 58.5 | element 9 |
| 17 | -178.69 | 10.22 | air |  |
| 18 | 80.489 | 3.59 | 1.84666 / 23.8 | element 10 |
| 19 | -117.581 | 1.8 | 1.72916 / 54.7 | element 11 |
| 20 | 38.409 | 5.45 | air |  |
| 21 | -114.99 | 1.7 | 1.834 / 37.2 | element 12 |
| 22 | 105.792 | 4.62 | air |  |
| 23 | 83.144 | 3.75 | 1.80518 / 25.4 | element 13 |
| 24 | -362.882 | 3.23 | air |  |
| 25 | 118.635 | 5.83 | 1.7495 / 35.3 | element 14 |
| 26 | -68.316 | 1.61 | 1.92286 / 18.9 | element 15 |
| 27 | -658.596 | 6.39 | air |  |
| 28 | infinity | 2 | 1.51633 / 64.1 |  |
| 29 | infinity | 59.361234 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.99 | mm | 1.18 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 59.36 | mm | 0.237 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
