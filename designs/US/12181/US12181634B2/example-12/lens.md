# Camera lens, 6 elements

- lens: US12181634B2/example-12
- source: US12181634B2
- example: Example 12, in text.md
- type: camera lens
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly". It has 6
elements with spherical surfaces only. The patent prints no focal length; the table gives 1.838 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.38175 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.4328 | 0.4488 | 1.54 / 55.7 | element 1, conic |
| 2 | 2.466425 | 0.7635 | air | conic |
| 3 | 2.77208 | 0.6542 | 1.55 / 56.1 | element 2, conic |
| 4 | -1.62574 | 0.2245 | air | conic |
| 5 | -5.65594 | 0.2396 | 1.65 / 20.4 | element 3, conic |
| 6 | 5.516029 | 0.089 | air | conic |
| 7 | 5.790858 | 0.3414 | 1.55 / 56.1 | element 4, conic |
| 8 | 3.574752 | 0.1799 | air | conic |
| 9 | 2.246711 | 0.8749 | 1.55 / 56.1 | element 5, conic |
| 10 | -1.40784 | 0.262 | air | conic |
| 11 | 0.605712 | 0.2324 | 1.65 / 20.4 | element 6, conic |
| 12 | 0.372462 | 0.4167 | air | conic |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.2675 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -95 |
| 2 | 0.0641 |
| 3 | -18.9452 |
| 4 | 3.1168 |
| 5 | 38.4936 |
| 6 | -28.2269 |
| 7 | -95 |
| 8 | -30.9255 |
| 9 | -2.4044 |
| 10 | -0.4631 |
| 11 | -7.229 |
| 12 | -3.6764 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.2675 | mm | 0.037 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.838 mm follows from the table.
