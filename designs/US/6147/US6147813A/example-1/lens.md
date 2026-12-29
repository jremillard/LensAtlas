# Camera lens, 3 elements, 24 mm, f/5.77

- lens: US6147813A/example-1
- source: US6147813A
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 5.77
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements with
spherical surfaces only. The focal length is 24 mm at f/5.77, with a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.0045 | 3.26454 | 1.747509 / 37.2611 | element 1, conic |
| 2 | 76.7339 | 1.32593 | air | conic |
| 3 | 23.8927 | 3 | 1.487 / 70.4 | element 2, conic |
| 4 | -6.99216 | 18.1643 | air | conic |
| 5 | -11.8156 | 1 | 1.62 / 60.3 | element 3 |
| 6 | -280.601 | 5.148377 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 1 |
| 2 | 9.219621 |
| 3 | -18.66172 |
| 4 | -1.13992 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
