# Camera lens, 7 elements, 148.5 mm, f/2.8

- lens: US6317275B1/embodiment-4
- source: US6317275B1
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.5
- f_number: 2.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Internal focusing telephoto
lens". It has 7 elements with spherical surfaces only. The focal length is 148.5 mm at f/2.8, with a
half field of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.404 | 6.76 | 1.48749 / 70.2 | element 1 |
| 2 | -1048.97 | 0.2 | air |  |
| 3 | 52.415 | 9.02 | 1.618 / 63.4 | element 2 |
| 4 | 148.669 | 0.2 | air |  |
| 5 | 37.58 | 8.39 | 1.618 / 63.4 | element 3 |
| 6 | 91.419 | 0.37 | air |  |
| 7 | 103.346 | 3.45 | 1.64769 / 33.8 | element 4 |
| 8 | 26.573 | 9.94 | air |  |
| 9 | 325.255 | 2.58 | 1.48749 / 70.2 | element 5 |
| 10 | 52.224 | 23.6 | air |  |
| 11 | -56.984 | 10 | 1.59778 / 61 | element 6 |
| 12 | -58.361 | 16.7 | air |  |
| 13 | 76.873 | 5.63 | 1.48749 / 70.2 | element 7 |
| 14 | 2882.299 | 62.003741 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.5 | mm | 0.594 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 62 | mm | 0.248 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
