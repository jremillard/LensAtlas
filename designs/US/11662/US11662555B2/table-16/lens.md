# Camera lens, 8 elements

- lens: US11662555B2/table-16
- source: US11662555B2
- example: Table 16, in text.md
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
+−+−+++− or +−+−+−−− refractive powers". It has 8 elements with spherical surfaces only. The patent prints no focal length; the table gives 3.891 mm.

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
| 1 | infinity | -0.4729 | air | 0 in the patent, stop |
| 2 | 1.5205 | 0.6468 | 1.55 / 56.1 | 1 in the patent, element 1, conic |
| 3 | 7.5661 | 0.1153 | air | 2 in the patent, conic |
| 4 | 5.7999 | 0.2517 | 1.67 / 20.4 | 3 in the patent, element 2, conic |
| 5 | 3.1406 | 0.2522 | air | 4 in the patent, conic |
| 6 | -1000 | 0.3225 | 1.55 / 56.1 | 5 in the patent, element 3, conic |
| 7 | -5.5173 | 0.025 | air | 6 in the patent, conic |
| 8 | -7.8566 | 0.2198 | 1.65 / 23.5 | 7 in the patent, element 4, conic |
| 9 | -8.7 | 0.025 | air | 8 in the patent, conic |
| 10 | -9.948 | 0.2 | 1.66 / 21.5 | 9 in the patent, element 5, conic |
| 11 | 36.2813 | 0.3146 | air | 10 in the patent, conic |
| 12 | 4.9205 | 0.325 | 1.67 / 20.4 | 11 in the patent, element 6, conic |
| 13 | 6.4535 | 0.1517 | air | 12 in the patent, conic |
| 14 | 11.3809 | 0.4489 | 1.66 / 21.5 | 13 in the patent, element 7, conic |
| 15 | 4.592 | 0.0911 | air | 14 in the patent, conic |
| 16 | 2.279 | 0.6798 | 1.54 / 55.7 | 15 in the patent, element 8, conic |
| 17 | 1.6635 | 0.3044 | air | 16 in the patent, conic |
| 18 | infinity | 0.11 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.2827 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | 0.0113 |
| 3 | -99 |
| 4 | -77.6419 |
| 5 | 6.2109 |
| 6 | 99 |
| 7 | 27.2142 |
| 8 | 58.6444 |
| 9 | 60.7796 |
| 10 | 73.3811 |
| 11 | 71.6085 |
| 12 | -19.85 |
| 13 | -96.4068 |
| 14 | -99 |
| 15 | -99 |
| 16 | -20.2597 |
| 17 | -0.7801 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.2827 | mm | 0.078 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.891 mm follows from the table.
