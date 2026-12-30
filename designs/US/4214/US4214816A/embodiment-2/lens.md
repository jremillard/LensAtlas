# Telephoto lens, 5 elements, 100 mm, f/2.8

- lens: US4214816A/embodiment-2
- source: US4214816A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "High speed telephoto lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.47 | 5.2 | 1.6204 / 60.3 | element 1 |
| 2 | 390.1 | 0.34 | air |  |
| 3 | 33.88 | 5.3 | 1.67 / 57.1 | element 2 |
| 4 | 78.93 | 1.8 | air |  |
| 5 | 180.2 | 4.3 | 1.683 / 32.1 | element 3 |
| 6 | 101.8 | 2.9 | air |  |
| 7 | 110.8 | 5.5 | 1.7552 / 27.5 | element 4 |
| 8 | 20.31 | 24.3 | air |  |
| 9 | 62.96 | 1.8 | 1.8052 / 25.4 | element 5 |
| 10 | 196.4 | 41.034823 | air | to the image |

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
