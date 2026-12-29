# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4286847A/embodiment-4
- source: US4286847A
- example: Embodiment 4, in text.md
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

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Lightweight inverted telephoto
type wide angle lens system". It has 8 elements with spherical surfaces only. The focal length is
100 mm at f/2.8, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.25 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 656 | 12 | 1.7106 / 43.2 | element 1 |
| 2 | 12987 | 0.49 | air |  |
| 3 | 111.09 | 4.5 | 1.5111 / 60.5 | element 2 |
| 4 | 48.47 | 24 | air |  |
| 5 | 112.17 | 4.5 | 1.5168 / 64.2 | element 3 |
| 6 | 50.24 | 32.58 | air |  |
| 7 | 157.13 | 40.08 | 1.7755 / 37.9 | element 4 |
| 8 | -803.79 | 14.5 | air |  |
| 9 | 394.63 | 8.3 | 1.7425 / 52.9 | element 5 |
| 10 | -126.51 | 8.01 | air |  |
| 11 | -235.87 | 10.65 | 1.8052 / 25.2 | element 6 |
| 12 | 125.8 | 5 | air |  |
| 13 | -250.3 | 9.5 | 1.6214 / 61.4 | element 7 |
| 14 | -82.3 | 0.49 | air |  |
| 15 | 1750.7 | 7.9 | 1.6583 / 58.6 | element 8 |
| 16 | -160.69 | 149.947771 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is next to the lens L5, on the object side of it. The middle of the
  space is taken.
