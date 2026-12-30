# Telephoto lens, 4 elements, 37.1 mm, f/4

- lens: US6778330B2/embodiment-1
- source: US6778330B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.1
- f_number: 4
- half_field_deg: 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PENTAX Corporation from the patent "Focusing apparatus of a telescopic lens
system". It has 4 elements with spherical surfaces only. The focal length is 37.1 mm at f/4, with a
half field of 4.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.276 | 2.5 | 1.51633 / 64.1 | element 1 |
| 2 | -20.958 | 1.2 | 1.60342 / 38 | element 2 |
| 3 | 316.548 | 11.14 | air |  |
| 4 | 11.057 | 1.5 | 1.51633 / 64.1 | element 3 |
| 5 | 26.198 | 1.887 | air |  |
| 6 | 9.813 | 1.2 | 1.60342 / 38 | element 4 |
| 7 | 6.5 | 11.992 | air |  |
| 8 | infinity | 2.35 | 1.51633 / 64.1 |  |
| 9 | infinity | 5.2 | air |  |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.500065 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.1 | mm | 0.148 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
