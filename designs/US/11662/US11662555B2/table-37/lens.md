# Camera lens, 8 elements

- lens: US11662555B2/table-37
- source: US11662555B2
- example: Table 37, in text.md
- type: camera lens
- elements: 8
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

A camera lens by ZHEJIANG SUNNY OPTICAL, CO., LTD from the patent "Optical imaging lens including
eight lenses of +−++−+−−, +−++−−+−, +−++−−−−, +−++−++−, +−+−−+−−, +−+−−−−−, +−+−++−− +−+−−++−,
+−+−+++− or +−+−+−−− refractive powers". It has 8 elements with spherical surfaces only. The patent prints no focal length; the table gives 4.637 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0298 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8454 | 0.7556 | 1.55 / 56.1 | element 1, conic |
| 2 | -1983.33 | 0.0596 | air | conic |
| 3 | 8.9333 | 0.242 | 1.65 / 23.5 | element 2, conic |
| 4 | 3.0484 | 0.4607 | air | conic |
| 5 | 37.4809 | 0.4734 | 1.55 / 56.1 | element 3, conic |
| 6 | -5.9196 | 0.0362 | air | conic |
| 7 | -9.9409 | 0.2 | 1.55 / 56.1 | element 4, conic |
| 8 | -19.0275 | 0.0716 | air | conic |
| 9 | -16 | 0.2534 | 1.66 / 21.5 | element 5, conic |
| 10 | -15 | 0.3006 | air | conic |
| 11 | 39.0602 | 0.4384 | 1.55 / 56.1 | element 6, conic |
| 12 | 7.0547 | 0.1775 | air | conic |
| 13 | 11.9221 | 0.6136 | 1.65 / 23.5 | element 7, conic |
| 14 | 5.955 | 0.1271 | air | conic |
| 15 | 2.5333 | 0.5601 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.7699 | 0.3385 | air | conic |
| 17 | infinity | 0.1155 | 1.52 / 64.2 |  |
| 18 | infinity | 0.3158 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.0692 |
| 2 | -0.0129 |
| 3 | -99 |
| 4 | 4.4544 |
| 5 | -42.0184 |
| 6 | 23.9843 |
| 7 | 45.8084 |
| 8 | 62.6019 |
| 9 | -54.7095 |
| 10 | -42.013 |
| 11 | -99 |
| 12 | -26.0012 |
| 13 | -1.2586 |
| 14 | -99 |
| 15 | -14.8657 |
| 16 | -0.8006 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3158 | mm | 0.093 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.637 mm follows from the table.
