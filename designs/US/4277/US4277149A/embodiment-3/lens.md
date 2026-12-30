# Camera lens, 6 elements, 1 mm, f/2

- lens: US4277149A/embodiment-3
- source: US4277149A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Modified gauss type lens system".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 28.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9285 | 0.06621 | 1.80741 / 31.6 | element 1 |
| 2 | 6.6429 | 0.0025 | air |  |
| 3 | 0.424 | 0.05506 | 1.72 / 52.1 | element 2 |
| 4 | 0.7729 | 0.02925 | air |  |
| 5 | 1.6497 | 0.0204 | 1.71736 / 29.4 | element 3 |
| 6 | 0.3272 | 0.23616 | air |  |
| 7 | -0.2499 | 0.01867 | 1.5927 / 35.3 | element 4 |
| 8 | -1.6006 | 0.08584 | 1.6968 / 55.5 | element 5 |
| 9 | -0.3352 | 0.0025 | air |  |
| 10 | -9.0315 | 0.06814 | 1.6968 / 55.5 | element 6 |
| 11 | -0.6329 | 0.900516 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.9008 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
