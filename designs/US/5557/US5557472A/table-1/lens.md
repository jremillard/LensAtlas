# Camera lens, 8 elements, 12.3 mm, f/0.82

- lens: US5557472A/table-1
- source: US5557472A
- example: Table 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 0.82
- half_field_deg: 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements with spherical surfaces only. The focal length is 12.3 mm at f/0.82, with a half
field of 19.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.59 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.238 | 6.1 | 1.834 / 37.2 | element 1 |
| 2 | -671.565 | 0.39 | air |  |
| 3 | 60.867 | 1.9 | 1.51762 / 68.4 | element 2 |
| 4 | 38.279 | 1.38 | air |  |
| 5 | -531.905 | 1.5 | 1.5 / 59.1 | element 3 |
| 6 | 8.193 | 5.54 | air |  |
| 7 | -7.297 | 2.27 | 1.84666 / 23.9 | element 4 |
| 8 | -11.221 | 3.18 | air |  |
| 9 | -80.165 | 4.46 | 1.84666 / 23.9 | element 5 |
| 10 | 18.391 | 7.55 | 1.77249 / 50.7 | element 6 |
| 11 | -20.71 | 0.1 | air |  |
| 12 | 27.669 | 5.64 | 1.51634 / 65.2 | element 7 |
| 13 | -40.774 | 0.22 | air |  |
| 14 | 15.717 | 5.86 | 1.7725 / 50.7 | element 8 |
| 15 | 44.354 | 5.92 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 |  |
| 17 | infinity | 0.003717 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: a diaphragm stands between the front and the rear lens group.
