# Camera lens, 4 elements, 100 mm, f/4.5

- lens: US4688906A/lens-table-2
- source: US4688906A
- example: Lens table 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Capitol Records from the patent "Three dimensional reflex lens systems". It has 4
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
13.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.4 | 3.12 | 1.8807 / 41.01 | element 1 |
| 2 | 29.5 | 5.94 | air |  |
| 3 | infinity | 22.91 | 1.8807 / 41.01 |  |
| 4 | infinity | 1.04 | air |  |
| 5 | 60.9 | 5.33 | 1.8503 / 32.23 | element 2 |
| 6 | -240.3 | 3.13 | air |  |
| 7 | infinity | 23.4 | 1.8807 / 41.01 |  |
| 8 | infinity | 2.22 | air |  |
| 9 | -107.2 | 4.17 | 1.8467 / 23.83 | element 3 |
| 10 | 86.1 | 2.81 | air |  |
| 11 | -1655.4 | 7.2 | 1.7885 / 50.48 | element 4 |
| 12 | -40.7 | 124.900574 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 124.9 | mm | 0.5 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
