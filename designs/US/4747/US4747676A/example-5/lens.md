# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4747676A/example-5
- source: US4747676A
- example: Example 5, in text.md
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
| 1 | 111.152 | 4.18 | 1.61272 / 58.8 | element 1 |
| 2 | 45.533 | 25.41 | air |  |
| 3 | -95.394 | 4.97 | 1.80518 / 25.4 | element 2 |
| 4 | -163.328 | 15.89 | air |  |
| 5 | 268.072 | 12.42 | 1.6968 / 55.5 | element 3 |
| 6 | -128.331 | 0.39 | air |  |
| 7 | 62.418 | 7.19 | 1.8061 / 40.9 | element 4 |
| 8 | 155.796 | 23.11 | air |  |
| 9 | infinity | 11.83 | 1.7847 / 26.2 | element 5 |
| 10 | 53.484 | 4.12 | air |  |
| 11 | -595.751 | 7.39 | 1.62041 / 60.3 | element 6 |
| 12 | -61.246 | 0.52 | air |  |
| 13 | 57.537 | 7.61 | 1.6968 / 55.5 | element 7 |
| 14 | 73.461 | 99.229894 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -129 | mm | 1.03 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
