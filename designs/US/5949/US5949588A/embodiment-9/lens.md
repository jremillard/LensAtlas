# Camera lens, 3 elements, 100 mm, f/8.28

- lens: US5949588A/embodiment-9
- source: US5949588A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8.28
- half_field_deg: 77.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/8.28, with a half field of 77.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.6929 | 1.67025 / 57.53 | element 1 |
| 2 | 81.8082 | 178.7159 | air |  |
| 3 | 105.0454 | 62.9568 | 1.86074 / 23.01 | element 2 |
| 4 | 52.2084 | 17.7701 | 1.67025 / 57.53 | element 3 |
| 5 | -244.5107 | 201.047014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 201.05 | mm | 0.804 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints it as 2A.
