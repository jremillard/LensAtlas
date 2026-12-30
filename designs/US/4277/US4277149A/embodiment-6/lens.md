# Camera lens, 6 elements, 1 mm, f/1.8

- lens: US4277149A/embodiment-6
- source: US4277149A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/1.8, with a half field
of 25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8064 | 0.065 | 1.757 / 47.7 | element 1 |
| 2 | 14.576 | 0.0025 | air |  |
| 3 | 0.45 | 0.07564 | 1.7885 / 45.7 | element 2 |
| 4 | 0.6442 | 0.03466 | air |  |
| 5 | 2.2136 | 0.021 | 1.7006 / 30.1 | element 3 |
| 6 | 0.3563 | 0.21591 | air |  |
| 7 | -0.3018 | 0.0189 | 1.5927 / 35.3 | element 4 |
| 8 | -1.322 | 0.09749 | 1.6968 / 55.5 | element 5 |
| 9 | -0.4032 | 0.0025 | air |  |
| 10 | 5.2744 | 0.0614 | 1.6968 / 55.5 | element 6 |
| 11 | -0.7687 | 0.798432 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7986 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
