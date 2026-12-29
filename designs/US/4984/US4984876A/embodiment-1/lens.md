# Camera lens, 8 elements, 25 mm, f/1.63

- lens: US4984876A/embodiment-1
- source: US4984876A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 25 mm at f/1.63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.064 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.03 | 4.1 | 1.691 / 54.75 | element 2 |
| 3 | -199.877 | 14.635 | air |  |
| 4 | -51.773 | 1 | 1.6935 / 50.29 | element 3 |
| 5 | 8.957 | 3.2 | 1.80518 / 25.43 | element 4 |
| 6 | 16.871 | 3 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 14.1 | 3.1 | 1.713 / 53.93 | element 5 |
| 9 | -42.404 | 2.624 | air |  |
| 10 | -13.251 | 4.931 | 1.7552 / 27.51 | element 6 |
| 11 | 17.883 | 1.611 | air |  |
| 12 | 65.1 | 4.466 | 1.67 / 57.07 | element 7 |
| 13 | -14.473 | 0.1 | air |  |
| 14 | 18.071 | 4.001 | 1.67 / 57.07 | element 8 |
| 15 | -112.445 | 2 | air |  |
| 16 | infinity | 3 | 1.5168 / 64.12 |  |
| 17 | infinity | 9.411816 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
