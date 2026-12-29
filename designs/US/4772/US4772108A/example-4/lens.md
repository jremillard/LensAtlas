# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4772108A/example-4
- source: US4772108A
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Macro lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
23.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.979 | 2.925 | 1.49782 / 66.8 | element 1 |
| 2 | 43.756 | 16.643 | air |  |
| 3 | 60.3 | 8.276 | 1.79952 / 42.2 | element 2 |
| 4 | -185.076 | 8.04 | air |  |
| 5 | -66.421 | 8.467 | 1.61293 / 37 | element 3 |
| 6 | 49.856 | 11.049 | air |  |
| 7 | 103.438 | 2.925 | 1.80518 / 25.4 | element 4 |
| 8 | 51.46 | 11.248 | 1.7725 / 49.6 | element 5 |
| 9 | -68.125 | 0.195 | air |  |
| 10 | -846.731 | 3.869 | 1.51742 / 52.4 | element 6 |
| 11 | -131.508 | 5.85 | air |  |
| 12 | -259.174 | 3.001 | 1.79952 / 42.2 | element 7 |
| 13 | 64.315 | 14.754 | air |  |
| 14 | 122.981 | 9.023 | 1.735 / 49.8 | element 8 |
| 15 | -172.686 | 73.624306 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
