# Camera lens, 8 elements, 51.61 mm, f/2.55

- lens: US4807983A/example-6
- source: US4807983A
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.61
- f_number: 2.55
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of extended focusing
range with improved stability of picture quality". It has 8 elements with spherical surfaces only.
The focal length is 51.61 mm at f/2.55, with a half field of 22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.2 | 2.8 | 1.7859 / 44.2 | element 1 |
| 2 | -646.44 | 0.15 | air |  |
| 3 | 20.2 | 2.97 | 1.8061 / 40.9 | element 2 |
| 4 | 44.49 | 0.7 | air |  |
| 5 | 84.16 | 2.07 | 1.69895 / 30.1 | element 3 |
| 6 | 15.86 | 4 | air |  |
| 7 | infinity | 5 | air | stop |
| 8 | -13.84 | 1.97 | 1.72825 / 28.5 | element 4 |
| 9 | -40 | 2.86 | 1.7859 / 44.2 | element 5 |
| 10 | -17.84 | 0.15 | air |  |
| 11 | -117.46 | 2.3 | 1.7725 / 49.6 | element 6 |
| 12 | -31.52 | 2 | air |  |
| 13 | -75.6 | 2.5 | 1.48749 / 70.2 | element 7 |
| 14 | -44.81 | 2 | air |  |
| 15 | -64.38 | 1.6 | 1.53172 / 48.9 | element 8 |
| 16 | -117.76 | 37.033132 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.61 | mm | 0.206 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
