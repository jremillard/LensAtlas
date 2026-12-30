# Telephoto lens, 6 elements, 100 mm, f/2

- lens: US4214816A/embodiment-3
- source: US4214816A
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Minolta Camera Kabushiki Kaisha from the patent "High speed telephoto lens
system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a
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
| 1 | 52.03 | 9 | 1.67 / 57.1 | element 1 |
| 2 | 528.4 | 0.26 | air |  |
| 3 | 41.09 | 8 | 1.713 / 53.9 | element 2 |
| 4 | 182.1 | 1.8 | air |  |
| 5 | 398.8 | 5 | 1.7552 / 27.5 | element 3 |
| 6 | 86.47 | 2.4 | air |  |
| 7 | 170.9 | 6.3 | 1.7552 / 27.5 | element 4 |
| 8 | -44.48 | 1.7 | 1.733 / 28.2 | element 5 |
| 9 | 22.96 | 29.9 | air |  |
| 10 | 58.39 | 2.1 | 1.8074 / 31.6 | element 6 |
| 11 | 250.3 | 31.920927 | air | to the image |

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
