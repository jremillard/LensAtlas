# Camera lens, 8 elements, 100 mm, f/2

- lens: US4174886A/embodiment-1
- source: US4174886A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto lens system".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field
of 32 degrees.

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
| 1 | 145.126 | 4.13 | 1.5714 / 57.2 | element 1 |
| 2 | 46.336 | 28.13 | air |  |
| 3 | 102.114 | 36.09 | 1.7725 / 50.1 | element 2 |
| 4 | -60.967 | 10.26 | 1.5714 / 26.7 | element 3 |
| 5 | -555.989 | 0.33 | air |  |
| 6 | 101.782 | 7.02 | 1.7579 / 48 | element 4 |
| 7 | 114.881 | 15.95 | air |  |
| 8 | -91.386 | 5 | 1.7006 / 30 | element 5 |
| 9 | 138.455 | 6.24 | air |  |
| 10 | -138.077 | 6.3 | 1.7885 / 46.1 | element 6 |
| 11 | -66.561 | 0.33 | air |  |
| 12 | 696.407 | 3 | 1.8052 / 25.2 | element 7 |
| 13 | 102.004 | 14.48 | 1.7883 / 47.7 | element 8 |
| 14 | -111.541 | 103.134943 | air | to the image |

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
