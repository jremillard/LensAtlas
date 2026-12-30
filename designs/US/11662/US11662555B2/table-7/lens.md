# Camera lens, 8 elements

- lens: US11662555B2/table-7
- source: US11662555B2
- example: Table 7, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL, CO., LTD from the patent "Optical imaging lens including
eight lenses of +−++−+−−, +−++−−+−, +−++−−−−, +−++−++−, +−+−−+−−, +−+−−−−−, +−+−++−− +−+−−++−,
+−+−+++− or +−+−+−−− refractive powers". It has 8 elements with spherical surfaces only. The patent prints no focal length; the table gives 4.34 mm, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01845 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8547 | 0.75 | 1.55 / 56.1 | element 1, conic |
| 2 | 76.7835 | 0.0369 | air | conic |
| 3 | 8.1191 | 0.2353 | 1.65 / 23.5 | element 2, conic |
| 4 | 3.1246 | 0.3923 | air | conic |
| 5 | 41.8652 | 0.3522 | 1.55 / 56.1 | element 3, conic |
| 6 | -5.9251 | 0.0252 | air | conic |
| 7 | -8.7429 | 0.2398 | 1.55 / 56.1 | element 4, conic |
| 8 | -8.6479 | 0.0835 | air | conic |
| 9 | -5.8262 | 0.2034 | 1.66 / 21.5 | element 5, conic |
| 10 | -14.4988 | 0.2781 | air | conic |
| 11 | 6.756 | 0.478 | 1.55 / 56.1 | element 6, conic |
| 12 | 6.1163 | 0.1662 | air | conic |
| 13 | 7.4801 | 0.5771 | 1.65 / 23.5 | element 7, conic |
| 14 | 7.0186 | 0.1681 | air | conic |
| 15 | 2.6259 | 0.5978 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.5996 | 0.3514 | air | conic |
| 17 | infinity | 0.1155 | 1.52 / 64.2 |  |
| 18 | infinity | 0.3287 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.0974 |
| 2 | -0.0308 |
| 3 | -80.9541 |
| 4 | 4.0993 |
| 5 | 99 |
| 6 | 23.7949 |
| 7 | 48.0767 |
| 8 | 45.5406 |
| 9 | -54.186 |
| 10 | 97.7405 |
| 11 | -26.2615 |
| 12 | -25.5957 |
| 13 | -8.9548 |
| 14 | -78.3663 |
| 15 | -12.7684 |
| 16 | -0.8109 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3287 | mm | 0.087 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.34 mm follows from the table.
