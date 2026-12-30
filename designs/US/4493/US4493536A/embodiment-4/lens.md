# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4493536A/embodiment-4
- source: US4493536A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.1 | 6 | 1.7725 / 49.77 | element 1 |
| 2 | 70.41 | 105.01 | air |  |
| 3 | 109.06 | 11.69 | 1.85 / 40.51 | element 2 |
| 4 | -301.43 | 28.12 | air |  |
| 5 | -62.93 | 15.91 | 1.80518 / 25.43 | element 3 |
| 6 | 184.62 | 2 | air |  |
| 7 | -597.88 | 7.41 | 1.801 / 46.54 | element 4 |
| 8 | -70.68 | 0.3 | air |  |
| 9 | -217.62 | 6.97 | 1.7725 / 49.77 | element 5 |
| 10 | -88.68 | 128.003651 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 128.01 | mm | 0.512 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
