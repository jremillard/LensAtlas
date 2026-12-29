# Camera lens, 8 elements, 100 mm, f/1.8

- lens: US4174886A/embodiment-3
- source: US4174886A
- example: Embodiment 3, in text.md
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
| 1 | 177.343 | 4.13 | 1.5714 / 52.7 | element 1 |
| 2 | 51.168 | 34.85 | air |  |
| 3 | 119.752 | 29.05 | 1.7725 / 50.1 | element 2 |
| 4 | -68.46 | 6.98 | 1.6172 / 54.1 | element 3 |
| 5 | -266.304 | 0.33 | air |  |
| 6 | 89.035 | 7.96 | 1.757 / 48 | element 4 |
| 7 | 111.312 | 16.4 | air |  |
| 8 | -161.294 | 11.38 | 1.6398 / 34.6 | element 5 |
| 9 | 96.801 | 8.42 | air |  |
| 10 | -259.252 | 3 | 1.8052 / 25.2 | element 6 |
| 11 | 105.488 | 15.18 | 1.7495 / 50.4 | element 7 |
| 12 | -82.211 | 0.33 | air |  |
| 13 | 523.503 | 8.08 | 1.7856 / 43 | element 8 |
| 14 | -190.489 | 104.123036 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
