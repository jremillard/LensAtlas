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
- half_field_deg: 8.8
- magnification: -0.104
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Co., Ltd. from the patent "Tessor type lens systems for facsimile". It
has 4 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 8.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1048.8 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.474 | 9.211 | 1.7725 / 49.6 | element 1 |
| 2 | 394.832 | 6.711 | air |  |
| 3 | -97.368 | 5.395 | 1.71736 / 29.5 | element 2 |
| 4 | 34.697 | 7.369 | air |  |
| 5 | -788.105 | 2.632 | 1.58144 / 40.7 | element 3 |
| 6 | 47.368 | 8.158 | 1.83481 / 42.7 | element 4 |
| 7 | -66.426 | 84.174 | air |  |
| 8 | infinity | 1.316 | 1.7725 / 49.6 |  |
| 9 | infinity | 2.52418 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.104, like the distance of the
  image.
