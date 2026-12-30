# Camera lens, 8 elements, 4.42 mm

- lens: US11662555B2/table-4
- source: US11662555B2
- example: Table 4, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: not given
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL, CO., LTD from the patent "Optical imaging lens including
eight lenses of +−++−+−−, +−++−−+−, +−++−−−−, +−++−++−, +−+−−+−−, +−+−−−−−, +−+−++−− +−+−−++−,
+−+−+++− or +−+−+−−− refractive powers". It has 8 elements with spherical surfaces only. The focal
length is 4.42 mm, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01665 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8338 | 0.77 | 1.55 / 56.1 | element 1, conic |
| 2 | 58.5075 | 0.0333 | air | conic |
| 3 | 7.917 | 0.248 | 1.65 / 23.5 | element 2, conic |
| 4 | 3.1517 | 0.4481 | air | conic |
| 5 | 50.171 | 0.3283 | 1.55 / 56.1 | element 3, conic |
| 6 | -6.1349 | 0.0256 | air | conic |
| 7 | -9.0427 | 0.2387 | 1.55 / 56.1 | element 4, conic |
| 8 | -8.7437 | 0.0724 | air | conic |
| 9 | -6.6008 | 0.2392 | 1.66 / 21.5 | element 5, conic |
| 10 | -28.3596 | 0.3031 | air | conic |
| 11 | 6.2815 | 0.4048 | 1.55 / 56.1 | element 6, conic |
| 12 | 4.5123 | 0.1578 | air | conic |
| 13 | 6.6387 | 0.5719 | 1.65 / 23.5 | element 7, conic |
| 14 | 9.4187 | 0.1407 | air | conic |
| 15 | 2.8866 | 0.6364 | 1.54 / 55.7 | element 8, conic |
| 16 | 1.6959 | 0.3515 | air | conic |
| 17 | infinity | 0.1155 | 1.52 / 64.2 |  |
| 18 | infinity | 0.3288 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.0639 |
| 2 | -0.0367 |
| 3 | -70.6432 |
| 4 | 4.4587 |
| 5 | -99 |
| 6 | 23.182 |
| 7 | 53.5095 |
| 8 | 47.9762 |
| 9 | -93.2381 |
| 10 | 99 |
| 11 | -20.3423 |
| 12 | -26.5637 |
| 13 | -3.5022 |
| 14 | -99 |
| 15 | -18.2402 |
| 16 | -0.8295 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
