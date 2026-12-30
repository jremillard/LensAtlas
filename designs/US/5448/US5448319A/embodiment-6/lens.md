# Camera lens, 4 elements, 7 mm, f/5.6

- lens: US5448319A/embodiment-6
- source: US5448319A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 5.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 4 elements with spherical surfaces only. The focal length is 7 mm at
f/5.6, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1431 | 1 | 1.6968 / 55.52 | element 1 |
| 2 | 3.2041 | 1.2 | air |  |
| 3 | infinity | 6.7 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.538 | air | stop |
| 6 | -31.7676 | 4.3104 | 1.6968 / 55.52 | element 2 |
| 7 | -6.6614 | 2.7256 | air |  |
| 8 | 14.1829 | 3.9936 | 1.497 / 81.61 | element 3 |
| 9 | -6.7283 | 1.4879 | 1.84666 / 23.78 | element 4 |
| 10 | -13.2892 | 5.533 | air |  |
| 11 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 12 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 13 | infinity | 0.6 | air |  |
| 14 | infinity | 1.31 | 1.48749 / 70.2 |  |
| 15 | infinity | 1.000019 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
