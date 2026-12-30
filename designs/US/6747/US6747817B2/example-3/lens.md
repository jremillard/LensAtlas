# Camera lens, 11 elements, 51 mm, f/1.83

- lens: US6747817B2/example-3
- source: US6747817B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51
- f_number: 1.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Macro lens, and camera comprising the same".
It has 11 elements with spherical surfaces only. The focal length is 51 mm at f/1.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.956 | 1.52 | 1.64769 / 33.79 | element 1 |
| 2 | -83.532 | 1 | air |  |
| 3 | -534.319 | 4.08 | 1.7725 / 49.6 | element 2 |
| 4 | -51.466 | 0.1 | air |  |
| 5 | 42.553 | 5.08 | 1.72916 / 54.68 | element 3 |
| 6 | -171439725.185 | 0.1 | air |  |
| 7 | 25.634 | 2.8 | 1.52249 / 59.84 | element 4 |
| 8 | 31.696 | 5.57 | air |  |
| 9 | -296.224 | 1.3 | 1.59551 / 39.24 | element 5 |
| 10 | 20.553 | 3.13 | air |  |
| 11 | infinity | 3.08 | air | stop |
| 12 | -21.557 | 1.35 | 1.58144 / 40.75 | element 6 |
| 13 | 102.583 | 1.21 | air |  |
| 14 | -308.613 | 4.5 | 1.497 / 81.54 | element 7 |
| 15 | -30.433 | 0.3 | air |  |
| 16 | 53.387 | 4.51 | 1.7725 / 49.6 | element 8 |
| 17 | -61.253 | 0.5 | air |  |
| 18 | 116624.465 | 1.38 | 1.51742 / 52.43 | element 9 |
| 19 | 36.25 | 1.94 | air |  |
| 20 | 83.298 | 1.2 | 1.76182 / 26.52 | element 10 |
| 21 | 38.827 | 4.19 | 1.741 / 52.64 | element 11 |
| 22 | -61.075 | 35.19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51 | mm | 0.204 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 17, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
