# Telephoto lens, 9 elements, 194.9 mm, f/2.8

- lens: US5325234A/example-2
- source: US5325234A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 194.9
- f_number: 2.8
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 9 elements with spherical surfaces only. The focal length is 194.9 mm at f/2.8, with a half
field of 6.3 degrees. The table gives it focused at infinity and at one near distance, to a
magnification of -0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d13 |
|---|---|---|---|
| 1 | infinity | 4.87 | 27.9 |
| 2 | 1223.5 | 17.88 | 14.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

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
| 10 | 176.08 | d10 | air |  |
| 11 | 3421.511 | 4.96 | 1.7495 / 35.3 | element 6 |
| 12 | -42.11 | 2 | 1.7 / 48.1 | element 7 |
| 13 | 42.11 | d13 | air |  |
| 14 | -47.092 | 2 | 1.7725 / 49.6 | element 8 |
| 15 | -60.35 | 3.27 | air |  |
| 16 | 89 | 4.45 | 1.51112 / 60.5 | element 9 |
| 17 | -89 | 67.555942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 194.9 | mm | 0.78 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.56 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 67.5559 | mm | 0.27 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 10, 13 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 1400 mm. The object distance
  from surface 1 follows from it.
