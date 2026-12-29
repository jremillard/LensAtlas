# Camera lens, 4 elements, 100 mm, f/2.6

- lens: US4810074A/embodiment-3
- source: US4810074A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
4 elements with spherical surfaces only. The focal length is 100 mm at f/2.6, with a half field of
31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.829 | 11.94 | 1.6968 / 56.47 | element 1 |
| 2 | 86.389 | 3.89 | air |  |
| 3 | -108.333 | 2.78 | 1.5927 / 35.3 | element 2 |
| 4 | 30.729 | 4.72 | air |  |
| 5 | 65.637 | 10.56 | 1.7545 / 51.57 | element 3 |
| 6 | -51.518 | 0.28 | air |  |
| 7 | -74.805 | 4.44 | 1.4914 / 57.82 | element 4 |
| 8 | -5624.9 | 75.815761 | air | to the image |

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
