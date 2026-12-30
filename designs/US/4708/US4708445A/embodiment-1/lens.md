# Camera lens, 9 elements, 1 mm, f/2

- lens: US4708445A/embodiment-1
- source: US4708445A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 22.8
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio photographic lens
system". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a
half field of 22.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 2.45572 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0333 | 0.0294 | 1.60342 / 38.01 | element 1 |
| 2 | 0.6959 | 0.0196 | air |  |
| 3 | 1.0209 | 0.0784 | 1.713 / 53.84 | element 2 |
| 4 | -1.5891 | 0.0006 | air |  |
| 5 | 0.5483 | 0.1407 | 1.7859 / 44.18 | element 3 |
| 6 | 1.0331 | 0.0395 | air |  |
| 7 | -3.476 | 0.0235 | 1.60562 / 43.72 | element 4 |
| 8 | 0.5679 | 0.2074 | air |  |
| 9 | -0.3035 | 0.0216 | 1.60729 / 49.19 | element 5 |
| 10 | -0.5006 | 0.0726 | 1.7352 / 41.08 | element 6 |
| 11 | -0.3651 | 0.002 | air |  |
| 12 | -11.4878 | 0.0468 | 1.72 / 50.25 | element 7 |
| 13 | -0.7911 | 0.002 | air |  |
| 14 | 2.7684 | 0.0725 | 1.72 / 50.25 | element 8 |
| 15 | -0.7107 | 0.0255 | 1.80518 / 25.43 | element 9 |
| 16 | -32.2084 | 1.32087 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
