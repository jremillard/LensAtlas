# Camera lens, 8 elements

- lens: US10495856B2/table-22
- source: US10495856B2
- example: Table 22, in text.md
- type: camera lens
- elements: 8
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

A camera lens from the patent "Wide-angle lenses with low distortion". It has 8 elements with
spherical surfaces only. The patent prints no focal length; the table gives 6.032 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.347 | 2.06 | 1.689 / 52.782 | element 1, conic |
| 2 | 6.533 | 6.735 | air | conic |
| 3 | infinity | 1.545 | 1.593 / 68.695 | element 2 |
| 4 | 10.056 | 5.272 | air |  |
| 5 | 44.988 | 5.394 | 1.697 / 55.534 | element 3 |
| 6 | -44.988 | 0.206 | air |  |
| 7 | 12.488 | 3.644 | 1.713 / 53.868 | element 4 |
| 8 | infinity | 6.125 | air |  |
| 9 | infinity | 0.101 | air | stop |
| 10 | 31.556 | 4 | 1.593 / 68.695 | element 5 |
| 11 | -4.532 | 0.824 | 1.728 / 28.315 | element 6 |
| 12 | -16.829 | 4.322 | air |  |
| 13 | -8.789 | 1.718 | 1.535 / 56.197 | element 7 |
| 14 | -7.183 | 0.206 | air |  |
| 15 | 12.824 | 2.936 | 1.535 / 56.197 | element 8 |
| 16 | 16.539 | 0.523 | air |  |
| 17 | infinity | 0.523 | 1.517 / 64.212 |  |
| 18 | infinity | 2.06 | air |  |
| 19 | infinity | 0.824 | 1.517 / 64.167 |  |
| 20 | infinity | 0.448 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -16.256 |
| 2 | -0.863 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.448 | mm | 0.12 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 6.032 mm follows from the table.
