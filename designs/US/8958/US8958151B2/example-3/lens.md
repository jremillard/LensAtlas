# Eyepiece, 7 elements, 17.5 to 8.75 mm

- lens: US8958151B2/example-3
- source: US8958151B2
- example: Example 3, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 8.75
- f_number: not given
- half_field_deg: 30 to 38
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Vision Co., Ltd. from the patent "Ocular zoom optical system and optical
instrument". It has 7 elements with spherical surfaces only. The focal length is 17.5 to 8.75 mm,
with a half field of 30 to 38 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 30 | 20.15 | 20 | 18.756599 |
| 2 | 12.1 | not given | not given | 32.74 | 11.14 | 16.670889 |
| 3 | 8.75 | not given | 38 | 44.87 | 0.74 | 17.134339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32 | 1.5 | 1.7 / 48.1 | element 1 |
| 2 | 15 | 5.5 | 1.8052 / 25.4 | element 2 |
| 3 | 36.1 | d3 | air |  |
| 4 | -1000 | 6 | 1.6204 / 60.3 | element 3 |
| 5 | -48.5 | 0.2 | air |  |
| 6 | 70 | 11.5 | 1.7292 / 54.7 | element 4 |
| 7 | -34.5 | 1.5 | 1.8052 / 25.4 | element 5 |
| 8 | -68.77 | d8 | air |  |
| 9 | 24.468 | 8.2 | 1.6935 / 53.2 | element 6, conic |
| 10 | -56.5 | 1.5 | 1.8052 / 25.4 | element 7 |
| 11 | 131.88 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 9 | -0.78 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 8.75 | mm | 0.035 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
