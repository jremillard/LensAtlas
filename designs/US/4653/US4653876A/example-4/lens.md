# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4653876A/example-4
- source: US4653876A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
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
7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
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
| 1 | 48.983 | 3.88 | 1.7859 / 44.2 | element 1 |
| 2 | 86.7 | 0.2 | air |  |
| 3 | 30.134 | 6.76 | 1.62299 / 58.1 | element 2 |
| 4 | 99.34 | 4.43 | air |  |
| 5 | -413.302 | 3.7 | 1.76182 / 26.6 | element 3 |
| 6 | 27 | 11.4 | air |  |
| 7 | 80.08 | 4.67 | 1.762 / 40.1 | element 4 |
| 8 | -80.08 | 4 | air |  |
| 9 | -42.52 | 3.57 | 1.76182 / 26.6 | element 5 |
| 10 | -34.82 | 13.61 | air |  |
| 11 | -30.398 | 1.92 | 1.72342 / 37.9 | element 6 |
| 12 | 234 | 0.2 | air |  |
| 13 | 79.392 | 4.65 | 1.60342 / 38 | element 7 |
| 14 | -125.054 | 37.557055 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.6 | mm | 0.15 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
