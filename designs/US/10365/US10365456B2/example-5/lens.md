# Camera lens, 7 elements

- lens: US10365456B2/example-5
- source: US10365456B2
- example: Example 5, in text.md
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
elements with spherical surfaces only. The patent prints no focal length; the table gives 4.522 mm.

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
| 1 | 2.004 | 0.44 | 1.544 / 56.1 | element 1 |
| 2 | 9.413 | 0.102 | air |  |
| 3 | 5.035 | 0.22 | 1.635 / 24 | element 2 |
| 4 | 2.52 | 0.305 | air |  |
| 5 | 4.272 | 0.481 | 1.544 / 56.1 | element 3, conic |
| 6 | -18.245 | 0.322 | air |  |
| 7 | -2.964 | 0.262 | 1.635 / 24 | element 4 |
| 8 | -2.883 | 0.125 | air | conic |
| 9 | -2.348 | 0.329 | 1.544 / 56.1 | element 5, conic |
| 10 | -1.975 | 0.15 | air | conic |
| 11 | 5.085 | 0.581 | 1.635 / 24 | element 6, conic |
| 12 | 2.965 | 0.516 | air |  |
| 13 | 2.794 | 0.5 | 1.544 / 56.1 | element 7 |
| 14 | 1.494 | 0.317 | air | conic |
| 15 | infinity | 0.3 | 1.517 / 64.2 | conic |
| 16 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -10.054 |
| 8 | -2.42 |
| 9 | -0.992 |
| 10 | 0.398 |
| 11 | -0.449 |
| 14 | -21.513 |
| 15 | -6.544 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.503 | mm | 0.09 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.522 mm follows from the table.
