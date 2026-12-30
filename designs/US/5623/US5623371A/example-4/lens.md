# Camera lens, 9 elements, 51.25 mm, f/2.85

- lens: US5623371A/example-4
- source: US5623371A
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 51.25
- f_number: 2.85
- half_field_deg: 23.11
- magnification: -0.974
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macro lens system". It has 9 elements
with spherical surfaces only. The focal length is 51.25 mm at f/2.85, with a half field of 23.11
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 77.5951 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.5229 | 1.7 | 1.74077 / 27.79 | element 1 |
| 2 | -92.1781 | 0.14 | air |  |
| 3 | 43.8548 | 3.399 | 1.83481 / 42.72 | element 2 |
| 4 | -113.7258 | 0.4 | air |  |
| 5 | 24.1658 | 2.694 | 1.83481 / 42.72 | element 3 |
| 6 | 41.0233 | 0.84 | air |  |
| 7 | 94.3732 | 1.15 | 1.57501 / 41.49 | element 4 |
| 8 | 16.2732 | 7.5599 | air |  |
| 9 | infinity | 4.385 | air | stop |
| 10 | -13.3928 | 1.45 | 1.69895 / 30.12 | element 5 |
| 11 | -517.0778 | 4.094 | 1.7725 / 49.6 | element 6 |
| 12 | -18.2778 | 0.298 | air |  |
| 13 | -102.601 | 2.382 | 1.83481 / 42.72 | element 7 |
| 14 | -35.3916 | 0.83 | air |  |
| 15 | -57.9973 | 5.5 | 1.58144 / 40.77 | element 8 |
| 16 | -20.9649 | 0.554 | air |  |
| 17 | -20.6841 | 1.9 | 1.834 / 37.17 | element 9 |
| 18 | -35.4807 | 88.4183 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.25 | mm | 0.205 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.974, like the distance of the
  image.
- The space after surface 8, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
