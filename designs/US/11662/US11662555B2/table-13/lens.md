# Camera lens, 8 elements, 3.87 mm

- lens: US11662555B2/table-13
- source: US11662555B2
- example: Table 13, in text.md
- type: camera lens
- elements: 8
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL, CO., LTD from the patent "Optical imaging lens including
eight lenses of +−++−+−−, +−++−−+−, +−++−−−−, +−++−++−, +−+−−+−−, +−+−−−−−, +−+−++−− +−+−−++−,
+−+−+++− or +−+−+−−− refractive powers". It has 8 elements with spherical surfaces only. The focal
length is 3.87 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4749 | air | 0 in the patent, stop |
| 2 | 1.5123 | 0.6364 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 6.8568 | 0.1135 | air | 2 in the patent, conic |
| 4 | 5.5906 | 0.2584 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 3.1716 | 0.2396 | air | 4 in the patent, conic |
| 6 | 146.8612 | 0.3149 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -5.6056 | 0.025 | air | 6 in the patent, conic |
| 8 | -7.9 | 0.2085 | 1.65 / 23.5 | 7 in the patent, element 4, conic |
| 9 | -8.7 | 0.0262 | air | 8 in the patent, conic |
| 10 | -10.1964 | 0.2 | 1.66 / 21.5 | 9 in the patent, element 5, conic |
| 11 | 31.8006 | 0.3201 | air | 10 in the patent, conic |
| 12 | 6.0174 | 0.3365 | 1.67 / 20.4 | 11 in the patent, element 6, conic |
| 13 | 9.5877 | 0.1401 | air | 12 in the patent, conic |
| 14 | 15.4711 | 0.4722 | 1.66 / 21.5 | 13 in the patent, element 7, conic |
| 15 | 4.7948 | 0.0824 | air | 14 in the patent, conic |
| 16 | 2.2737 | 0.6798 | 1.54 / 55.7 | 15 in the patent, element 8, conic |
| 17 | 1.6633 | 0.307 | air | 16 in the patent, conic |
| 18 | infinity | 0.11 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.2853 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.0233 |
| 3 | -94.5715 |
| 4 | -87.0628 |
| 5 | 6.067 |
| 6 | -99 |
| 7 | 27.6823 |
| 8 | 60.359 |
| 9 | 58.1909 |
| 10 | 74.6613 |
| 11 | -61.6234 |
| 12 | -18.5077 |
| 13 | -85.2838 |
| 14 | -99 |
| 15 | -99 |
| 16 | -19.4557 |
| 17 | -0.7818 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
