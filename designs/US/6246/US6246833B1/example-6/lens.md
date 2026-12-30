# Camera lens, 11 elements, 100 mm, f/3.5

- lens: US6246833B1/example-6
- source: US6246833B1
- example: Example 6, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens and photographing
apparatus having the same". It has 11 elements with spherical surfaces only. The focal length is 100
mm at f/3.5, with a half field of 12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.81 | 3.92 | 1.64 / 60.1 | element 1 |
| 2 | -199.157 | 0.1 | air |  |
| 3 | 41.882 | 1.87 | 1.80518 / 25.4 | element 2 |
| 4 | 24.928 | 0.58 | air |  |
| 5 | 25.365 | 7 | 1.6425 / 58.4 | element 3 |
| 6 | 324.383 | 3 | air |  |
| 7 | -217.441 | 1.2 | 1.81554 / 44.4 | element 4 |
| 8 | 42.461 | 1.26 | air |  |
| 9 | 94.675 | 1.2 | 1.62041 / 60.3 | element 5 |
| 10 | 24.672 | 3.85 | 1.84666 / 23.8 | element 6 |
| 11 | 46.121 | 23.696 | air |  |
| 12 | infinity | 21.181 | air | stop |
| 13 | -96.958 | 3 | 1.744 / 44.8 | element 7 |
| 14 | -45.359 | 0.1 | air |  |
| 15 | 48.636 | 6.28 | 1.744 / 44.8 | element 8 |
| 16 | -37.075 | 0.1 | air |  |
| 17 | -36.187 | 3.27 | 1.6727 / 32.1 | element 9 |
| 18 | 35.195 | 6.14 | air |  |
| 19 | -32.224 | 4.05 | 1.883 / 40.8 | element 10 |
| 20 | -55.438 | 0.15 | air |  |
| 21 | 149.632 | 3.78 | 1.803 / 46.7 | element 11 |
| 22 | -79.849 | 65.308707 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 12, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
