# Camera lens, 9 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-6
- source: US4764000A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 9 elements with spherical surfaces only. The focal length
is 100 mm at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1678.865 | 3.5 | 1.618 / 63.45 | element 1 |
| 2 | -133.505 | 0.15 | air |  |
| 3 | 41.012 | 3.6 | 1.7725 / 49.77 | element 2 |
| 4 | 88.521 | 0.15 | air |  |
| 5 | 29.608 | 5.2 | 1.7725 / 49.77 | element 3 |
| 6 | 125.483 | 0.11 | air |  |
| 7 | 140.816 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 21.666 | 5.5 | air |  |
| 9 | 7721.406 | 1.8 | 1.6968 / 56.47 | element 5 |
| 10 | 67.239 | 7.8 | air |  |
| 11 | -27.191 | 3.5 | 1.834 / 37.05 | element 6 |
| 12 | -27.737 | 24 | air |  |
| 13 | -26.855 | 2.5 | 1.80741 / 31.59 | element 7 |
| 14 | -35.426 | 0.15 | air |  |
| 15 | -54.306 | 3.2 | 1.618 / 63.45 | element 8 |
| 16 | -36.698 | 0.15 | air |  |
| 17 | 115.51 | 3.6 | 1.618 / 63.45 | element 9 |
| 18 | -266.613 | 49.798541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
