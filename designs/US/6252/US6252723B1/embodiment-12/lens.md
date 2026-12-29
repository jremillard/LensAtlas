# Camera lens, 5 elements, 1.21 mm, f/6.8

- lens: US6252723B1/embodiment-12
- source: US6252723B1
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.21
- f_number: 6.8
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 5
elements with spherical surfaces only. The focal length is 1.21 mm at f/6.8, with a half field of
37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.78 | element 1 |
| 2 | 0.7403 | 0.4194 | air |  |
| 3 | infinity | 0.2 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | 2.1275 | 1.7387 | 1.68893 / 31.07 | element 2 |
| 6 | -1.3323 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 282.6298 | 0.2 | 1.84666 / 23.78 | element 3 |
| 9 | 2.6319 | 1.40581 | air |  |
| 10 | 4.5636 | 0.8674 | 1.883 / 40.76 | element 4 |
| 11 | -1.756 | 0.2 | 1.84666 / 23.78 | element 5 |
| 12 | -4.2149 | 0.1 | air |  |
| 13 | infinity | 0.62 | 1.514 / 75 |  |
| 14 | infinity | 1.212 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | -0.07587 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.006 | printed | lens table of Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 37.4 deg | 1.1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.72109). The
  patent means something else, or the number was misread.
- The space after surface 7, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
