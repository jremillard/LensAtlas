# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4258985A/embodiment-1
- source: US4258985A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8,
with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.485 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4488.98 | 13.5 | 1.6935 / 53.61 | element 1 |
| 2 | -759.55 | 0.42 | air |  |
| 3 | 132.45 | 4 | 1.5213 / 51.19 | element 2 |
| 4 | 48.88 | 12 | air |  |
| 5 | 101.16 | 4 | 1.5182 / 59.11 | element 3 |
| 6 | 46.6 | 23.22 | air |  |
| 7 | 86.11 | 40 | 1.762 / 40.33 | element 4 |
| 8 | -309.71 | 10.97 | air |  |
| 9 | -333.34 | 7 | 1.7495 / 50.41 | element 5 |
| 10 | -93.53 | 8.6 | air |  |
| 11 | -78.73 | 10.65 | 1.8052 / 25.21 | element 6 |
| 12 | 166.05 | 3.5 | air |  |
| 13 | -230.47 | 6.5 | 1.7725 / 50.14 | element 7 |
| 14 | -61.73 | 0.42 | air |  |
| 15 | 1940.2 | 5.4 | 1.6935 / 50.47 | element 8 |
| 16 | -168.51 | 129.350937 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is next to the lens L5, on the object side of it. The middle of the
  space is taken.
