# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4211472A/embodiment-2
- source: US4211472A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Wide angle objective lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.417 | 5.5 | 1.5814 / 40.9 | element 1 |
| 2 | 58.286 | 20.23 | air |  |
| 3 | 50.287 | 15.32 | 1.7725 / 50.1 | element 2 |
| 4 | -484.179 | 6.02 | 1.6129 / 37 | element 3 |
| 5 | 327.216 | 13.61 | air |  |
| 6 | -35.164 | 12 | 1.62 / 36.3 | element 4 |
| 7 | -42.542 | 0.42 | air |  |
| 8 | -810.58 | 12 | 1.781 / 44.8 | element 5 |
| 9 | -35.001 | 5.95 | 1.8052 / 25.2 | element 6 |
| 10 | -70.196 | 14.02 | air |  |
| 11 | -33.895 | 5.5 | 1.62 / 36.3 | element 7 |
| 12 | -61.002 | 63.281369 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
