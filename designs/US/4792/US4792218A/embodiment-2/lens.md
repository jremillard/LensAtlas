# Projection lens, 7 elements, 259.729 mm, f/1.45

- lens: US4792218A/embodiment-2
- source: US4792218A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 259.729
- f_number: 1.45
- half_field_deg: 25
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens for
high definition TV". It has 7 elements with spherical surfaces only. The focal length is 259.729 mm
at f/1.45, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.403 | 18 | 1.59143 / 61.25 | element 1 |
| 2 | 3129.676 | 1 | air |  |
| 3 | 173.581 | 24 | 1.68082 / 55.52 | element 2 |
| 4 | 666.633 | 22.05 | air |  |
| 5 | -1577.059 | 9 | 1.76168 / 27.53 | element 3 |
| 6 | 184.935 | 56.84 | air |  |
| 7 | 314.512 | 15 | 1.68082 / 55.52 | element 4 |
| 8 | -1231.735 | 67.33 | air |  |
| 9 | 280.976 | 33.5 | 1.49383 / 57.7 | element 5 |
| 10 | -614.804 | 78.35 | air |  |
| 11 | -96.269 | 5 | 1.49383 / 57.7 | element 6, conic |
| 12 | infinity | 22.27 | 1.4 / 50.7 |  |
| 13 | infinity | 16 | 1.54 / 50.7 | element 7 |
| 14 | 4000 | -12.288751 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 11 | 0.703666 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 259.729 | mm | 1.04 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 369.449 | mm | 2.96 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 395.394 | mm | 3.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
