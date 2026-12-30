# Telephoto lens, 6 elements, 100 mm, f/2

- lens: US4214816A/embodiment-4
- source: US4214816A
- example: Embodiment 4, in text.md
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
| 1 | 50.73 | 10.7 | 1.67 / 57.1 | element 1 |
| 2 | 713.9 | 0.13 | air |  |
| 3 | 41.72 | 7.6 | 1.72 / 52.1 | element 2 |
| 4 | 244.1 | 1.4 | air |  |
| 5 | 632.1 | 5.3 | 1.7174 / 29.4 | element 3 |
| 6 | 76.49 | 2.4 | air |  |
| 7 | 224.8 | 6.1 | 1.7552 / 27.5 | element 4 |
| 8 | -41.73 | 1.9 | 1.74 / 28.3 | element 5 |
| 9 | 23.43 | 30.3 | air |  |
| 10 | 59.47 | 2.2 | 1.8074 / 31.6 | element 6 |
| 11 | 354.2 | 31.813958 | air | to the image |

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
