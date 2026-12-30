# Camera lens, 7 elements

- lens: US10365456B2/example-3
- source: US10365456B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has 7
elements with spherical surfaces only. The patent prints no focal length; the table gives 4.269 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.802 | 0.54 | 1.544 / 56.1 | element 1 |
| 2 | 13.001 | 0.104 | air |  |
| 3 | 4.169 | 0.242 | 1.635 / 24 | element 2 |
| 4 | 2.233 | 0.301 | air |  |
| 5 | 6.476 | 0.398 | 1.544 / 56.1 | element 3, conic |
| 6 | -4.982 | 0.347 | air |  |
| 7 | -1.252 | 0.24 | 1.635 / 24 | element 4 |
| 8 | -1.895 | 0.164 | air | conic |
| 9 | -1.547 | 0.242 | 1.544 / 56.1 | element 5, conic |
| 10 | -1.551 | 0.1 | air | conic |
| 11 | 2.535 | 0.554 | 1.635 / 24 | element 6, conic |
| 12 | 2.455 | 0.281 | air |  |
| 13 | 2.075 | 0.537 | 1.544 / 56.1 | element 7 |
| 14 | 1.514 | 0.252 | air | conic |
| 15 | infinity | 0.3 | 1.517 / 64.2 | conic |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -7.719 |
| 8 | -2.215 |
| 9 | -0.619 |
| 10 | 0.052 |
| 11 | -0.35 |
| 14 | -15.289 |
| 15 | -8.51 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.6 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.269 mm follows from the table.
