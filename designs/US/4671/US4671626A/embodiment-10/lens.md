# Camera lens, 5 elements, 100 mm, f/2

- lens: US4671626A/embodiment-10
- source: US4671626A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.174 | 9 | 1.85 / 39.92 | element 1 |
| 2 | 241.075 | 0.5 | air |  |
| 3 | 38.328 | 6.2 | 1.72 / 50.31 | element 2 |
| 4 | 50.157 | 3.15 | air |  |
| 5 | 197.147 | 2.57 | 1.75 / 25.14 | element 3 |
| 6 | 28.54 | 17.6 | air |  |
| 7 | -29.591 | 5.55 | 1.4914 / 57.82 | element 4 |
| 8 | -41.495 | 0.5 | air |  |
| 9 | 296.299 | 8 | 1.6583 / 58.52 | element 5 |
| 10 | -50.857 | 72.245804 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
