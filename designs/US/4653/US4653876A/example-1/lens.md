# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4653876A/example-1
- source: US4653876A
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Close-up lens system". It has
8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
12.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.8061 / 40.9 | element 1 |
| 2 | -131.03 | 0.1 | air |  |
| 3 | 32.996 | 6.74 | 1.691 / 54.8 | element 2 |
| 4 | 102.824 | 6.66 | air |  |
| 5 | -99.32 | 2 | 1.69895 / 30.1 | element 3 |
| 6 | 30.282 | 13.2 | air |  |
| 7 | 189.195 | 3 | 1.5927 / 35.3 | element 4 |
| 8 | 37.149 | 7.8 | 1.67003 / 47.3 | element 5 |
| 9 | -46.681 | 7.85 | air |  |
| 10 | 2379.272 | 5 | 1.6393 / 44.9 | element 6 |
| 11 | -50.723 | 6.02 | air |  |
| 12 | -39.034 | 2.3 | 1.79952 / 42.2 | element 7 |
| 13 | 60.801 | 5.93 | air |  |
| 14 | 48.573 | 5.13 | 1.5927 / 35.3 | element 8 |
| 15 | 382.221 | 37.907195 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
