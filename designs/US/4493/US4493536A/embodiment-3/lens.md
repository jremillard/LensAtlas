# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4493536A/embodiment-3
- source: US4493536A
- example: Embodiment 3, in text.md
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
| 1 | 158.67 | 6.11 | 1.8205 / 43 | element 1 |
| 2 | 54.8 | 42.3 | air |  |
| 3 | 120.47 | 38 | 1.878 / 38.14 | element 2 |
| 4 | -172.17 | 29.65 | air |  |
| 5 | -70.83 | 15.81 | 1.75 / 25.14 | element 3 |
| 6 | 198.71 | 3.1 | air |  |
| 7 | -265.57 | 7 | 1.729 / 53.48 | element 4 |
| 8 | -75.64 | 0.3 | air |  |
| 9 | 4152.3 | 8.49 | 1.72 / 54.71 | element 5 |
| 10 | -91.58 | 127.064964 | air | to the image |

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
- **Doubtful: the back focus.** The patent prints L.B. = 129.07. The table gives 127.07 with the
  printed focal length, so 129.07 is probably a misprint. It is not among the expected results.
