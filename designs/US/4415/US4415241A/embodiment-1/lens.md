# Reproduction lens, 4 elements, 100 mm, f/4.5

- lens: US4415241A/embodiment-1
- source: US4415241A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 17.6
- magnification: -0.104
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Co., Ltd. from the patent "Tessor type lens systems for facsimile". It
has 4 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 17.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object: the document. It touches surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 13.158 | 1.51633 / 64.1 | glass plate under the document |
| 2 | infinity | 1039.145 | air |  |
| 3 | 39.474 | 9.211 | 1.7725 / 49.6 | element 1 |
| 4 | 394.832 | 6.711 | air |  |
| 5 | -97.368 | 5.395 | 1.71736 / 29.5 | element 2 |
| 6 | 34.697 | 7.369 | air |  |
| 7 | -788.105 | 2.632 | 1.58144 / 40.7 | element 3 |
| 8 | 47.368 | 8.158 | 1.83481 / 42.7 | element 4 |
| 9 | -66.426 | 84.174 | air |  |
| 10 | infinity | 1.316 | 1.7725 / 49.6 |  |
| 11 | infinity | 2.53478 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| magnification | magnification |  | -0.10395 |  | 0.0004 | printed | lens table of Embodiment 1 in text.md, -1/9.62 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The first row of the table (13.158, 1.51633) is the glass plate that carries the document. The
  distance from the plate to the lens is printed as 1039.145.
- The angle of 17.6 degrees is the half angle of image (text: w).
