# Camera lens, 6 elements, 1 mm, f/3.5

- lens: US4165916A/table-1
- source: US4165916A
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system with close
object focusing aberration correction". It has 6 elements with spherical surfaces only. The focal
length is 1 mm at f/3.5, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.087 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.452 | 0.048 | 1.7755 / 37.9 | element 1 |
| 2 | 0.788 | 0.003 | air |  |
| 3 | 0.293 | 0.082 | 1.6779 / 55.5 | element 2 |
| 4 | -16.234 | 0.028 | 1.6545 / 33.9 | element 3 |
| 5 | 0.201 | 0.174 | air |  |
| 6 | -0.223 | 0.04 | 1.6815 / 36.8 | element 4 |
| 7 | -0.348 | 0.003 | air |  |
| 8 | -1.916 | 0.05 | 1.6589 / 56.5 | element 5 |
| 9 | -0.282 | 0.02 | air |  |
| 10 | -0.271 | 0.02 | 1.6583 / 57.4 | element 6 |
| 11 | -0.329 | 0.691917 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.69 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- The setting for close objects at a magnification of 0.25, with two changed air spaces. The object
  distance is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is inside the first lens group, which ends in front of the air space
  dA. The middle of the space is taken.
