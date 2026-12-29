# Projection lens, 6 elements, 135.8 mm, f/1.3

- lens: US4950062A/embodiment-3
- source: US4950062A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.8
- f_number: 1.3
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens". It
has 6 elements with spherical surfaces only. The focal length is 135.8 mm at f/1.3, with a half
field of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.566 | 13 | 1.493834 / 56.9 | element 1, conic |
| 2 | 1150.616 | 65.98 | air | conic |
| 3 | 119.259 | 27 | 1.518253 / 64 | element 2 |
| 4 | -188.291 | 0.63 | air |  |
| 5 | -263.246 | 4.8 | 1.624084 / 36.1 | element 3 |
| 6 | 349.81 | 20 | air |  |
| 7 | 127.71 | 15.3 | 1.493834 / 56.9 | element 4, conic |
| 8 | -1148.49 | 69.25 | air | conic |
| 9 | -55.638 | 5 | 1.493834 / 56.9 | element 5, conic |
| 10 | -60 | 11.76 | 1.4 | element 6 |
| 11 | infinity | 10.4 | 1.54 |  |
| 12 | infinity | -17.29071 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -5.08789 |
| 2 | 195.225 |
| 7 | 3.5409 |
| 8 | -290.282 |
| 9 | -0.0903765 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.8 | mm | 0.543 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
