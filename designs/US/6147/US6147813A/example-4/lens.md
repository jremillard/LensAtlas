# Telephoto lens, 3 elements, 28 mm, f/6.73

- lens: US6147813A/example-4
- source: US6147813A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 6.73
- half_field_deg: 0.64
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements with
spherical surfaces only. The focal length is 28 mm at f/6.73, with a half field of 0.64 degrees.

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
- Half field: 0.637172 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.8628 | 1.79176 | 1.745816 / 40.5067 | element 1, conic |
| 2 | 2644.19 | 0.637172 | air | conic |
| 3 | 79.7756 | 3 | 1.487 / 70.4 | element 2, conic |
| 4 | -6.35765 | 22.5567 | air | conic |
| 5 | -13.9 | 1 | 1.514065 / 67.6202 | element 3, conic |
| 6 | -3428.52 | 5.147297 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 1 |
| 2 | -31 |
| 3 | -21 |
| 4 | -0.807969 |
| 5 | -2.032804 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
