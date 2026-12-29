# Camera lens, 3 elements, 26.39 mm, f/6.35

- lens: US6147813A/example-2
- source: US6147813A
- example: Example 2, in text.md
- type: camera lens
- elements: 3
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.39
- f_number: 6.35
- half_field_deg: 26.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements with
spherical surfaces only. The focal length is 26.39 mm at f/6.35, with a half field of 26.39 degrees.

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
- Half field: 26.39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.6495 | 1.10013 | 1.734826 / 36.9615 | element 1, conic |
| 2 | 1621.7 | 0.79621 | air | conic |
| 3 | 87.2737 | 2.922 | 1.492609 / 67.0644 | element 2, conic |
| 4 | -6.04327 | 19.9535 | air | conic |
| 5 | -13.3418 | 1 | 1.55385 / 64.3311 | element 3, conic |
| 6 | -1907.72 | 5.379005 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.794321 |
| 2 | -30.88028 |
| 3 | -21 |
| 4 | -0.780337 |
| 5 | -1.296758 |
| 6 | -2065.763 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.39 | mm | 0.106 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
