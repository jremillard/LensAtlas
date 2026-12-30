# Camera lens, 8 elements, 59 mm, f/2.06

- lens: US8547645B2/embodiment-4
- source: US8547645B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59
- f_number: 2.06
- half_field_deg: 13.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system". It has 8 elements with
spherical surfaces only. The focal length is 59 mm at f/2.06, with a half field of 13.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.282 | 3.68 | 1.757 / 47.7 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 31.4 | 3.75 | 1.883 / 40.8 | element 2 |
| 4 | 42.505 | 1.9 | air |  |
| 5 | 186.077 | 1.76 | 1.6727 / 32.2 | element 3 |
| 6 | 25.377 | 9.1317 | air |  |
| 7 | infinity | 4 | air | stop |
| 8 | -21.956 | 1.34 | 1.71736 / 29.5 | element 4 |
| 9 | 215.898 | 9.45 | 1.6968 / 55.5 | element 5 |
| 10 | -32.424 | 0.1 | air |  |
| 11 | 184.91 | 3.27 | 1.834 / 37.3 | element 6 |
| 12 | -68.965 | 1.0643 | air |  |
| 13 | -140.665 | 3 | 1.883 / 40.8 | element 7 |
| 14 | -46.304 | 4.9 | air |  |
| 15 | -34.821 | 1.2 | 1.72825 / 28.3 | element 8 |
| 16 | -75.573 | 35.0017 | air |  |
| 17 | infinity | 3 | 1.5168 / 64.2 |  |
| 18 | infinity | 1.000188 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59 | mm | 0.236 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
