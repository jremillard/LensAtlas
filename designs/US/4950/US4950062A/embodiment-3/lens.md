# Projection lens, 6 elements, 135.8 mm, f/1.3

- lens: US4950062A/embodiment-3
- source: US4950062A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.8
- f_number: 1.3
- half_field_deg: 22.5
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens". It
has 6 elements and 5 aspheric surfaces. The focal length is 135.8 mm at f/1.3, with a half field of
22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.566 | 13 | 1.493834 / 56.9 | element 1, asphere |
| 2 | 1150.616 | 65.98 | air | asphere |
| 3 | 119.259 | 27 | 1.518253 / 64 | element 2 |
| 4 | -188.291 | 0.63 | air |  |
| 5 | -263.246 | 4.8 | 1.624084 / 36.1 | element 3 |
| 6 | 349.81 | 20 | air |  |
| 7 | 127.71 | 15.3 | 1.493834 / 56.9 | element 4, asphere |
| 8 | -1148.49 | 69.25 | air | asphere |
| 9 | -55.638 | 5 | 1.493834 / 56.9 | element 5, asphere |
| 10 | -60 | 11.76 | 1.4 | element 6 |
| 11 | infinity | 10.4 | 1.54 |  |
| 12 | infinity | -17.29071 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.08789 | -2.82412E-08 | -1.91102E-11 | -1.8659E-15 | -1.72773E-19 |
| 2 | 195.225 | -6.67435E-08 | -1.86886E-11 | -5.52365E-17 | -2.73816E-19 |
| 7 | 3.5409 | 7.19186E-08 | 1.31845E-11 | -5.89345E-15 | 5.47376E-18 |
| 8 | -290.282 | 3.81014E-07 | 4.347E-11 | -7.92356E-15 | 8.44363E-18 |
| 9 | -0.0903765 | -1.09203E-06 | 3.53853E-10 | -2.18574E-14 | -9.53015E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.8 | mm | 0.543 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
