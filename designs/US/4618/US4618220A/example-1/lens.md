# Zoom lens, 13 elements, 103 mm, f/4.5

- lens: US4618220A/example-1
- source: US4618220A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 103 mm at f/4.5, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.46 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 59.49 | 7 | 1.618 / 63.4 | element 2 |
| 3 | -1037.84 | 0.15 | air |  |
| 4 | 110.78 | 4 | 1.618 / 63.4 | element 3 |
| 5 | -1888.22 | 1.97 | air |  |
| 6 | -256.99 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 113.61 | 5.54 | air |  |
| 8 | -121.66 | 3.9 | 1.84666 / 23.9 | element 5 |
| 9 | -30.8 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 234.21 | 1.86 | air |  |
| 11 | -55.78 | 1.36 | 1.6968 / 55.5 | element 7 |
| 12 | 199.81 | 17.8 | air |  |
| 13 | 126.42 | 6.8 | 1.6583 / 53.4 | element 8 |
| 14 | -28.53 | 1.5 | 1.84666 / 23.9 | element 9 |
| 15 | -55.96 | 4 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 49.8 | 7 | 1.58904 / 53.2 | element 10 |
| 18 | -87.1 | 1.9 | 1.841 / 43.2 | element 11 |
| 19 | 3540.44 | 51.02 | air |  |
| 20 | 86.07 | 4 | 1.57845 / 41.5 | element 12 |
| 21 | -353.4 | 5.98 | air |  |
| 22 | -34.68 | 2 | 1.72 / 46 | element 13 |
| 23 | -113.86 | 50.531135 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103 | mm | 0.412 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 12, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
