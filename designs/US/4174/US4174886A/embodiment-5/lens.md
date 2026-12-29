# Camera lens, 8 elements, 100 mm, f/1.8

- lens: US4174886A/embodiment-5
- source: US4174886A
- example: Embodiment 5, in text.md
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
| 1 | 99.599 | 4.13 | 1.5699 / 48 | element 1 |
| 2 | 45.656 | 35.84 | air |  |
| 3 | 120.226 | 34.94 | 1.7883 / 47.7 | element 2 |
| 4 | -59.547 | 7.9 | 1.571 / 50.9 | element 3 |
| 5 | -1164.245 | 0.42 | air |  |
| 6 | 132.776 | 7 | 1.757 / 48 | element 4 |
| 7 | 141.043 | 18.85 | air |  |
| 8 | -83.962 | 5 | 1.7006 / 30 | element 5 |
| 9 | 161.142 | 6.9 | air |  |
| 10 | -142.461 | 7.85 | 1.7883 / 47.7 | element 6 |
| 11 | -67.804 | 0.42 | air |  |
| 12 | 348.652 | 3 | 1.8052 / 25.2 | element 7 |
| 13 | 102.967 | 13.5 | 1.7725 / 50.1 | element 8 |
| 14 | -122.555 | 103.257474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
