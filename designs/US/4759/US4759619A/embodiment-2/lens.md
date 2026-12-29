# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4759619A/embodiment-2
- source: US4759619A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system with a rear focusing unit". It has 8 elements with spherical surfaces only. The focal
length is 100 mm at f/2.8, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 513.998 | 11.928 | 1.7106 / 43.25 | element 1 |
| 2 | 1868.913 | 0.487 | air |  |
| 3 | 112.337 | 4.472 | 1.51112 / 60.5 | element 2 |
| 4 | 63.104 | 38.618 | air |  |
| 5 | 164.899 | 4.473 | 1.5168 / 64.2 | element 3 |
| 6 | 48.365 | 32.52 | air |  |
| 7 | 145.409 | 39.838 | 1.77551 / 37.9 | element 4 |
| 8 | -652.456 | 14.413 | air |  |
| 9 | 563.726 | 8.25 | 1.741 / 52.67 | element 5 |
| 10 | -138.385 | 7.968 | air |  |
| 11 | -149.947 | 10.586 | 1.80518 / 25.4 | element 6 |
| 12 | 152.777 | 7.317 | air |  |
| 13 | -144.962 | 8.13 | 1.62135 / 61.28 | element 7 |
| 14 | -76.722 | 0.487 | air |  |
| 15 | 715.199 | 11.382 | 1.6583 / 58.52 | element 8 |
| 16 | -111.865 | 150.427752 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
