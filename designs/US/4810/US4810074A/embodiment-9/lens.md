# Camera lens, 4 elements, 100 mm, f/2.9

- lens: US4810074A/embodiment-9
- source: US4810074A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
4 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field of
28.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.924 | 12.15 | 1.78831 / 47.32 | element 1 |
| 2 | 84.246 | 3.17 | air |  |
| 3 | -117.253 | 3.29 | 1.67339 / 29.25 | element 2 |
| 4 | 34.308 | 4.28 | air |  |
| 5 | 91.96 | 8.1 | 1.78831 / 47.32 | element 3 |
| 6 | -51.279 | 0.46 | air |  |
| 7 | -56.543 | 3.04 | 1.4914 / 57.82 | element 4 |
| 8 | -126.582 | 77.500971 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
