# Camera lens, 8 elements, 99.99 mm, f/2

- lens: US6317275B1/embodiment-6
- source: US6317275B1
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.99
- f_number: 2
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 8 elements with spherical surfaces only. The focal length is 99.99 mm at f/2, with a
half field of 14.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.35 | 6.71 | 1.618 / 63.4 | element 1 |
| 2 | -1667.09 | 0.2 | air |  |
| 3 | 49.369 | 6.02 | 1.618 / 63.4 | element 2 |
| 4 | 90.156 | 0.2 | air |  |
| 5 | 29.291 | 6.51 | 1.744 / 44.8 | element 3 |
| 6 | 40.491 | 2.32 | 1.80518 / 25.4 | element 4 |
| 7 | 22.62 | 10.31 | air |  |
| 8 | 959.428 | 2.02 | 1.48749 / 70.2 | element 5 |
| 9 | 43.102 | 23.01 | air |  |
| 10 | -31.835 | 1.92 | 1.71736 / 29.5 | element 6 |
| 11 | 138.512 | 5.5 | 1.70154 / 41.2 | element 7 |
| 12 | -36.119 | 5.9 | air |  |
| 13 | 98.102 | 4.75 | 1.7859 / 44.2 | element 8 |
| 14 | -141.43 | 51.083482 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.99 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 51.06 | mm | 0.204 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
