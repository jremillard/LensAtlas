# Eyepiece, 8 elements, 17.5 to 8.75 mm

- lens: US8958151B2/table-1
- source: US8958151B2
- example: Table 1, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 8.75
- f_number: not given
- half_field_deg: 32 to 40
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular zoom optical system and optical
instrument". It has 8 elements with spherical surfaces only. The focal length is 17.5 to 8.75 mm,
with a half field of 32 to 40 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 32 | 18.44 | 18.89 | 17.982266 |
| 2 | 12.4 | not given | not given | 29.7 | 10.83 | 16.083284 |
| 3 | 8.75 | not given | 40 | 42.3 | 0.7 | 16.511548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.438 | 1.5 | 1.5168 / 64.1 | element 1 |
| 2 | 17.5 | 4.5 | 1.7174 / 29.5 | element 2 |
| 3 | 36.5 | 3.7 | air |  |
| 4 | -36.5 | 1.2 | 1.5168 / 64.1 | element 3 |
| 5 | 64 | d5 | air |  |
| 6 | -170 | 6.5 | 1.6516 / 58.5 | element 4 |
| 7 | -36.5 | 0.2 | air |  |
| 8 | 64 | 12.2 | 1.7292 / 54.7 | element 5 |
| 9 | -34 | 2 | 1.8052 / 25.4 | element 6 |
| 10 | -80 | d10 | air |  |
| 11 | 24.468 | 8.1 | 1.6935 / 53.2 | element 7, conic |
| 12 | -60 | 1.5 | 1.8052 / 25.4 | element 8 |
| 13 | 114.92 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 11 | -0.72 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 12.4 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 8.75 | mm | 0.035 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
