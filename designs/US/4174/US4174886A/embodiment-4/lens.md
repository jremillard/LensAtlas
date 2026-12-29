# Camera lens, 8 elements, 100 mm, f/1.8

- lens: US4174886A/embodiment-4
- source: US4174886A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto lens system".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half
field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.848 | 4.13 | 1.5697 / 49.3 | element 1 |
| 2 | 47.717 | 29.95 | air |  |
| 3 | 116.247 | 35.07 | 1.7725 / 50.1 | element 2 |
| 4 | -58.237 | 13.06 | 1.589 / 48.6 | element 3 |
| 5 | -461.944 | 0.33 | air |  |
| 6 | 97.093 | 8.53 | 1.757 / 48 | element 4 |
| 7 | 106.274 | 18.05 | air |  |
| 8 | -90.705 | 5 | 1.6398 / 34.6 | element 5 |
| 9 | 145.37 | 8.42 | air |  |
| 10 | -185.567 | 7.95 | 1.785 / 50.4 | element 6 |
| 11 | -69.947 | 0.33 | air |  |
| 12 | 375.427 | 3 | 1.8052 / 25.2 | element 7 |
| 13 | 90.403 | 13.5 | 1.7495 / 50.4 | element 8 |
| 14 | -147.336 | 103.937507 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
