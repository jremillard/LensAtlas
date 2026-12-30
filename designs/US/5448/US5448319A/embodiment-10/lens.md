# Camera lens, 3 elements, 7 mm, f/8

- lens: US5448319A/embodiment-10
- source: US5448319A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 3 elements. The focal length is 7 mm at f/8, with a half field of 31
degrees.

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
| 1 | 16.4159 | 1 | 1.54814 / 45.78 | element 1 |
| 2 | 5.4595 | 7.584 | air |  |
| 3 | infinity | 6.72 | 1.8061 / 40.95 |  |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 0.3187 | air | stop |
| 6 | 4.1585 | 1.8069 | 1.84666 / 23.78 | element 2 |
| 7 | 2.337 | 1.9711 | 1.51633 / 64.15 | element 3 |
| 8 | -13.2147 | 5.2588 | air |  |
| 9 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 10 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 11 | infinity | 1.000347 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: r7 is printed as -2.3370. With 2.3370 the focal length (7.0003), the image
  distance (1.0003) and the printed focal lengths of both groups follow.
- The table heading prints the image distance behind the last surface as S = 1.
