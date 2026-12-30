# Zoom lens, 7 elements, 36 mm

- lens: US4074931A/example-2
- source: US4074931A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable focal length lens
system". It has 7 elements with spherical surfaces only. The focal length is 36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.093 | 1.98 | 1.757 / 47.9 | element 1 |
| 2 | 28.42 | 9.85 | air |  |
| 3 | -119.378 | 1.4 | 1.6935 / 50.8 | element 2 |
| 4 | 79.402 | 3.21 | air |  |
| 5 | 32 | 54.563 | 1.77551 / 37.8 | element 3 |
| 6 | -1111.494 | 47.085 | air |  |
| 7 | 52.129 | 5 | 1.726 / 53.6 | element 4 |
| 8 | -187.526 | 2 | air |  |
| 9 | 35.85 | 6.41 | 1.795 / 45.2 | element 5 |
| 10 | 83.058 | 2.59 | air |  |
| 11 | -122.606 | 13.33 | 1.80518 / 25.4 | element 6 |
| 12 | 26.523 | 3.78 | air |  |
| 13 | 101.957 | 3.8 | 1.757 / 47.9 | element 7 |
| 14 | -47.12 | 22.862469 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
