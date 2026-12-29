# Camera lens, 7 elements, 1 mm, f/2

- lens: US4165916A/table-3
- source: US4165916A
- example: Table 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Objective lens system with close
object focusing aberration correction". It has 7 elements with spherical surfaces only. The focal
length is 1 mm at f/2, with a half field of 23.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.124 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.666 | 0.093 | 1.6935 / 50.3 | element 1 |
| 2 | 5.009 | 0.004 | air |  |
| 3 | 0.433 | 0.084 | 1.67 / 47.1 | element 2 |
| 4 | 0.695 | 0.025 | air |  |
| 5 | 1.4 | 0.027 | 1.6545 / 33.9 | element 3 |
| 6 | 0.293 | 0.248 | air |  |
| 7 | -0.273 | 0.024 | 1.6477 / 33.9 | element 4 |
| 8 | -3.777 | 0.097 | 1.6779 / 55.5 | element 5 |
| 9 | -0.367 | 0.003 | air |  |
| 10 | 8.963 | 0.07 | 1.6935 / 51.9 | element 6 |
| 11 | -0.577 | 0.06 | air |  |
| 12 | -0.423 | 0.03 | 1.6975 / 58.3 | element 7 |
| 13 | -0.454 | 0.715029 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.71 | mm | 0.006 | printed | lens table of Table 3 in text.md |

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
