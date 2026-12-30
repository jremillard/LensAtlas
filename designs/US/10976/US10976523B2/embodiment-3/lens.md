# Camera lens, 7 elements

- lens: US10976523B2/embodiment-3
- source: US10976523B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly". It
has 7 elements with spherical surfaces only. The patent prints no focal length; the table gives 4.138 mm, with a half field of
37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1094 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8613 | 0.5896 | 1.55 / 56.1 | element 1, conic |
| 2 | 4.3099 | 0.1 | air | conic |
| 3 | 12.6161 | 0.19 | 1.67 / 20.4 | element 2, conic |
| 4 | 4.1 | 0.2188 | air | conic |
| 5 | 2.1506 | 0.4773 | 1.55 / 56.1 | element 3, conic |
| 6 | 10.6629 | 0.5887 | air | conic |
| 7 | -4.7485 | 0.19 | 1.65 / 73.5 | element 4, conic |
| 8 | -6.7801 | 0.203 | air | conic |
| 9 | 6.7924 | 0.7024 | 1.55 / 56.1 | element 5, conic |
| 10 | -19.2185 | 0.4429 | air | conic |
| 11 | -4.8401 | 0.3906 | 1.65 / 23.5 | element 6, conic |
| 12 | -5.7986 | 0.1443 | air | conic |
| 13 | -2.8386 | 0.3216 | 1.54 / 55.7 | element 7, conic |
| 14 | 7.6717 | 0.4458 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.0658 |
| 2 | 2.2903 |
| 3 | 17.8062 |
| 4 | 0.1 |
| 5 | -1.1057 |
| 6 | 61.891 |
| 7 | 5.2157 |
| 8 | 8.8851 |
| 9 | -13.5545 |
| 10 | 38.4079 |
| 11 | 1.1809 |
| 12 | -0.7146 |
| 13 | 0.0473 |
| 14 | -99 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.4458 | mm | 0.083 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.138 mm follows from the table.
