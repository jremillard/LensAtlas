# Telephoto lens, 3 elements, 26 mm, f/6.25

- lens: US6147813A/example-3
- source: US6147813A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 6.25
- half_field_deg: 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements with
spherical surfaces only. The focal length is 26 mm at f/6.25, with a half field of 1.99 degrees.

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
- Half field: 1.99137 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.4866 | 1.52301 | 1.776099 / 33.859 | element 1, conic |
| 2 | 1000 | 0.995683 | air | conic |
| 3 | 63.3212 | 3 | 1.5168 / 64.2 | element 2, conic |
| 4 | -6.92786 | 19.7362 | air | conic |
| 5 | -12.5532 | 1 | 1.642041 / 60.3 | element 3 |
| 6 | -71.5476 | 5.125216 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 2.403018 |
| 2 | -31 |
| 3 | -21 |
| 4 | -0.954396 |
| 6 | -33.72678 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
