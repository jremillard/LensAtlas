# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US4364643A/embodiment-3
- source: US4364643A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture ratio photographic lens". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.155945 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.82369 | 0.11817 | 1.788 / 47.4 | element 1 |
| 2 | 5.9679 | 0.00291 | air |  |
| 3 | 0.54669 | 0.08638 | 1.788 / 47.4 | element 2 |
| 4 | 0.85236 | 0.03547 | air |  |
| 5 | 1.68536 | 0.04456 | 1.6668 / 33 | element 3 |
| 6 | 0.35451 | 0.31189 | air |  |
| 7 | -0.36419 | 0.03293 | 1.80518 / 25.4 | element 4 |
| 8 | -31.3634 | 0.14015 | 1.7725 / 49.6 | element 5 |
| 9 | -0.58732 | 0.00291 | air |  |
| 10 | -3.94968 | 0.10073 | 1.863 / 41.5 | element 6 |
| 11 | -0.72005 | 0.00291 | air |  |
| 12 | 2.37377 | 0.06199 | 1.7725 / 49.6 | element 7 |
| 13 | -4.76363 | 0.707699 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two hollow surfaces. The middle of the space is taken.
