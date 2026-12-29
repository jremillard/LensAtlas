# Projection lens, 7 elements, 260.076 mm, f/1.45

- lens: US4792218A/embodiment-1
- source: US4792218A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 260.076
- f_number: 1.45
- half_field_deg: 24.6
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens for
high definition TV". It has 7 elements with spherical surfaces only. The focal length is 260.076 mm
at f/1.45, with a half field of 24.6 degrees.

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
- Half field: 24.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.091 | 17.5 | 1.59143 / 61.25 | element 1 |
| 2 | 2791.969 | 1 | air |  |
| 3 | 172.476 | 23.5 | 1.68082 / 55.52 | element 2 |
| 4 | 638.51 | 23.76 | air |  |
| 5 | -1583.198 | 8.5 | 1.76168 / 27.53 | element 3 |
| 6 | 184.524 | 59.22 | air |  |
| 7 | 261.306 | 17.5 | 1.59143 / 61.25 | element 4 |
| 8 | -974.879 | 59.53 | air |  |
| 9 | 302.376 | 29.5 | 1.49383 / 57.7 | element 5 |
| 10 | -753.19 | 83.65 | air |  |
| 11 | -100.754 | 5 | 1.49383 / 57.7 | element 6, conic |
| 12 | infinity | 23.83 | 1.4 / 50.7 |  |
| 13 | infinity | 16 | 1.54 / 50.7 | element 7 |
| 14 | 4000 | -13.624563 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 11 | 0.119206 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 260.076 | mm | 1.04 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 350.273 | mm | 2.8 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | 440.981 | mm | 3.53 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
