# Zoom lens, 8 elements, 36 mm, f/3.4

- lens: US4733952A/embodiment-1
- source: US4733952A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.4
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 36 mm at f/3.4, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.744 | 1.9 | 1.6968 / 55.5 | element 1 |
| 2 | 16.94 | 7.76 | air |  |
| 3 | -145.408 | 1.79 | 1.6968 / 55.5 | element 2 |
| 4 | 145.408 | 0.48 | air |  |
| 5 | 23.032 | 2.93 | 1.76182 / 26.6 | element 3 |
| 6 | 30.477 | 21.692 | air |  |
| 7 | 23.243 | 3.05 | 1.713 / 53.9 | element 4 |
| 8 | infinity | 1.99 | air |  |
| 9 | 16.693 | 2.85 | 1.713 / 53.9 | element 5 |
| 10 | 31.549 | 0.962 | air |  |
| 11 | -680 | 2.25 | 1.80518 / 25.5 | element 6 |
| 12 | 14.507 | 2.95 | air |  |
| 13 | 85.7 | 2.55 | 1.68893 / 31.2 | element 7 |
| 14 | -38.821 | 2.585 | air |  |
| 15 | 38.993 | 2 | 1.5168 / 64.2 | element 8 |
| 16 | 45.01 | 38.920909 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.92 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
