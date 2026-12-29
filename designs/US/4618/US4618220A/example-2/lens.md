# Zoom lens, 12 elements, 103 mm, f/4.5

- lens: US4618220A/example-2
- source: US4618220A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 103
- f_number: 4.5
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 103 mm at f/4.5, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.54 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 48.97 | 7 | 1.53996 / 59.5 | element 2 |
| 3 | -384.66 | 0.15 | air |  |
| 4 | 157.01 | 3 | 1.51633 / 64.1 | element 3 |
| 5 | 315.56 | 1.63 | air |  |
| 6 | -360.24 | 1.6 | 1.71285 / 43.2 | element 4 |
| 7 | 44.79 | 4.13 | air |  |
| 8 | -42.08 | 1.6 | 1.7432 / 49.3 | element 5 |
| 9 | 39.05 | 5 | 1.80518 / 25.4 | element 6 |
| 10 | -131.66 | 16.56 | air |  |
| 11 | 168.47 | 6.8 | 1.62374 / 47.1 | element 7 |
| 12 | -30.21 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -54.76 | 4 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 53.59 | 8 | 1.6393 / 44.9 | element 9 |
| 16 | -81.31 | 1.9 | 1.84666 / 23.9 | element 10 |
| 17 | 904.24 | 70.65 | air |  |
| 18 | -25.9 | 1.78 | 1.6935 / 53.2 | element 11 |
| 19 | -38.22 | 0.15 | air |  |
| 20 | 61.74 | 3.6 | 1.6727 / 32.1 | element 12 |
| 21 | 82.98 | 43.15234 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103 | mm | 0.412 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
