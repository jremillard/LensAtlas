# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4286847A/embodiment-3
- source: US4286847A
- example: Embodiment 3, in text.md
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
- Stop: 9.035 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 741.89 | 7.29 | 1.6975 / 48.3 | element 1 |
| 2 | -9737.1 | 0.4 | air |  |
| 3 | 106.02 | 5.67 | 1.5168 / 64.1 | element 2 |
| 4 | 47.11 | 17.31 | air |  |
| 5 | 176.84 | 5.05 | 1.5168 / 64.1 | element 3 |
| 6 | 54.71 | 32.45 | air |  |
| 7 | 173.3 | 20.82 | 1.834 / 37.1 | element 4 |
| 8 | 7558.58 | 18.07 | air |  |
| 9 | 130.26 | 10.88 | 1.67 / 57.1 | element 5 |
| 10 | -427.84 | 15.47 | air |  |
| 11 | -665.16 | 7.86 | 1.8052 / 25.4 | element 6 |
| 12 | 109.14 | 4.12 | air |  |
| 13 | -675.77 | 8.12 | 1.5168 / 64.1 | element 7 |
| 14 | -70.39 | 0.4 | air |  |
| 15 | -3960.4 | 7 | 1.6214 / 61.3 | element 8 |
| 16 | -134.18 | 152.212017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is next to the lens L5, on the object side of it. The middle of the
  space is taken.
