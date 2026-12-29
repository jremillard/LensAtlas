# Camera lens, 5 elements, 100 mm, f/2

- lens: US4671626A/embodiment-17
- source: US4671626A
- example: Embodiment 17, in text.md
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
| 1 | 51.273 | 8.25 | 1.807 / 39.71 | element 1 |
| 2 | 231.226 | 0.31 | air |  |
| 3 | 37.016 | 7.79 | 1.7725 / 49.77 | element 2 |
| 4 | 46.977 | 2.75 | air |  |
| 5 | 140.095 | 2 | 1.8052 / 25.43 | element 3 |
| 6 | 26.067 | 20.34 | air |  |
| 7 | -24.408 | 3.91 | 1.4914 / 57.82 | element 4 |
| 8 | -32.338 | 0.15 | air |  |
| 9 | 455.413 | 8.99 | 1.618 / 63.45 | element 5 |
| 10 | -41.697 | 71.789485 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
