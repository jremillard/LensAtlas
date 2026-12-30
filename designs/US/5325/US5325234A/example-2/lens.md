# Telephoto lens, 9 elements, 194.9 mm, f/2.8

- lens: US5325234A/example-2
- source: US5325234A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 194.9
- f_number: 2.8
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 194.9 mm at f/2.8, with a half
field of 6.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.693 | 8.29 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 51.4 | 11.49 | 1.497 / 81.6 | element 2 |
| 4 | 168.593 | 0.3 | air |  |
| 5 | 43.195 | 9.43 | 1.497 / 81.6 | element 3 |
| 6 | 97.81 | 1.11 | air |  |
| 7 | 137.977 | 2.5 | 1.60342 / 38 | element 4 |
| 8 | 30.398 | 22.44 | air |  |
| 9 | 83.33 | 3.69 | 1.48749 / 70.2 | element 5 |
| 10 | 176.08 | 4.87 | air |  |
| 11 | 3421.511 | 4.96 | 1.7495 / 35.3 | element 6 |
| 12 | -42.11 | 2 | 1.7 / 48.1 | element 7 |
| 13 | 42.11 | 27.9 | air |  |
| 14 | -47.092 | 2 | 1.7725 / 49.6 | element 8 |
| 15 | -60.35 | 3.27 | air |  |
| 16 | 89 | 4.45 | 1.51112 / 60.5 | element 9 |
| 17 | -89 | 67.555942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 194.9 | mm | 0.78 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 67.56 | mm | 0.27 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
