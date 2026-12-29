# Camera lens, 8 elements, 12.3 mm, f/0.82

- lens: US5557472A/embodiment-2
- source: US5557472A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 0.82
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements with spherical surfaces only. The focal length is 12.3 mm at f/0.82, with a half
field of 19.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.51 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.907 | 5.4 | 1.834 / 37.2 | element 1 |
| 2 | -285.74 | 0.35 | air |  |
| 3 | 64.604 | 1.9 | 1.5 / 72.2 | element 2 |
| 4 | 40.142 | 1.6 | air |  |
| 5 | -68.464 | 1.5 | 1.5 / 56.5 | element 3 |
| 6 | 8.523 | 6.15 | air |  |
| 7 | -8.209 | 2 | 1.84666 / 23.9 | element 4 |
| 8 | -11.874 | 3.02 | air |  |
| 9 | -141.119 | 6.81 | 1.84666 / 23.9 | element 5 |
| 10 | 17.702 | 7.87 | 1.7725 / 50.7 | element 6 |
| 11 | -23.085 | 0.1 | air |  |
| 12 | 26.152 | 6.09 | 1.5 / 67.1 | element 7 |
| 13 | -39.173 | 0.1 | air |  |
| 14 | 15.759 | 5.69 | 1.804 / 46.6 | element 8 |
| 15 | 32.932 | 6.26 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 |  |
| 17 | infinity | -0.000147 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: a diaphragm stands between the front and the rear lens group.
