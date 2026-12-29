# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-2
- source: US4747676A
- example: Example 2, in text.md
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
| 1 | 87.887 | 4.19 | 1.62041 / 60.3 | element 1 |
| 2 | 41.957 | 26.2 | air |  |
| 3 | -73.736 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -125.579 | 8.96 | air |  |
| 5 | -1075.784 | 12.95 | 1.6935 / 53.2 | element 3 |
| 6 | -91.267 | 3.58 | air |  |
| 7 | 64.206 | 11.12 | 1.8061 / 40.9 | element 4 |
| 8 | 203.026 | 25.44 | air |  |
| 9 | infinity | 3.01 | 1.80518 / 25.4 | element 5 |
| 10 | 57.15 | 3.71 | air |  |
| 11 | 5869.878 | 8.81 | 1.63854 / 55.4 | element 6 |
| 12 | -61.501 | 0.26 | air |  |
| 13 | 51.338 | 7.19 | 1.713 / 53.8 | element 7 |
| 14 | 57.606 | 101.22765 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -134 | mm | 1.07 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
