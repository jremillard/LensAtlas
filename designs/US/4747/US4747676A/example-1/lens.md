# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-1
- source: US4747676A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asashi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle seven-element lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.694 | 4.19 | 1.62041 / 60.3 | element 1 |
| 2 | 40.957 | 25.41 | air |  |
| 3 | -78.203 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -174.219 | 2.26 | air |  |
| 5 | -202.514 | 12.95 | 1.7725 / 49.7 | element 3 |
| 6 | -84.758 | 0.39 | air |  |
| 7 | 63.494 | 11.77 | 1.8061 / 40.9 | element 4 |
| 8 | 282.74 | 29.05 | air |  |
| 9 | -182.342 | 5.23 | 1.80518 / 25.4 | element 5 |
| 10 | 68.63 | 2.54 | air |  |
| 11 | 434.174 | 6.4 | 1.7725 / 49.7 | element 6 |
| 12 | -62.338 | 0.36 | air |  |
| 13 | 49.062 | 7.19 | 1.71736 / 29.5 | element 7 |
| 14 | 55.98 | 97.320799 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -150.8 | mm | 1.21 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
