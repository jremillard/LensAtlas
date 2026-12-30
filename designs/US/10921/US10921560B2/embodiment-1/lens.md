# Wide-angle lens, 5 elements

- lens: US10921560B2/embodiment-1
- source: US10921560B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements with spherical surfaces only. The patent prints no focal length; the table gives 2.92 mm, with a half
field of 45.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0751 | air | 0 in the patent, stop |
| 2 | 2.1064 | 0.3999 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | -327.9802 | 0.3567 | air | 2 in the patent, conic |
| 4 | -4.716 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 12.095 | 0.0629 | air | 4 in the patent, conic |
| 6 | 12.3975 | 0.7224 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -2.5649 | 0.182 | air | 6 in the patent, conic |
| 8 | -4.2325 | 0.4816 | 1.55 / 56.1 | 7 in the patent, element 4, conic |
| 9 | -0.9969 | 0.4668 | air | 8 in the patent, conic |
| 10 | -1.8535 | 0.3068 | 1.55 / 56.1 | 9 in the patent, element 5, conic |
| 11 | 1.5773 | 0.4138 | air | 10 in the patent, conic |
| 12 | infinity | 0.11 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3793 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.3325 |
| 3 | -42.4702 |
| 4 | 21.1906 |
| 5 | 24.6215 |
| 6 | -94.8027 |
| 7 | 0.4522 |
| 8 | 9.825 |
| 9 | -3.8134 |
| 10 | -0.0426 |
| 11 | -2.1268 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3793 | mm | 0.058 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.92 mm follows from the table.
