# Camera lens, 5 elements, 16.419 mm

- lens: US12422649B2/table-20
- source: US12422649B2
- example: Table 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.419
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly and
imaging device including five lenses of −++−+, +++−+, −++−− or −+−+− refractive powers". It has 5
elements and 4 aspheric surfaces. The focal length is 16.419 mm, with a half field of 15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3487 | 1.85 | 1.59 / 63.25 | element 1, asphere |
| 2 | 6.8457 | 0.9491 | air | asphere |
| 3 | infinity | 3.9173 | air | stop |
| 4 | 29.6908 | 3.8175 | 1.69 / 63.41 | element 2, asphere |
| 5 | -12.2196 | 0.4809 | air | asphere |
| 6 | 14.4203 | 4.3873 | 1.57 / 57.51 | element 3 |
| 7 | -16.1011 | 3.0115 | 1.50 / 25.89 | element 4 |
| 8 | 7.3798 | 1.7424 | air |  |
| 9 | -17.2551 | 5.0013 | 1.70 / 27.25 | element 5 |
| 10 | -19.8898 | 1 | air |  |
| 11 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 12 | infinity | 2.3764 | air |  |
| 13 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.1476 | -1.1945E-03 | -1.6293E-05 | 5.3488E-07 | -1.3831E-08 | 2.0354E-10 |
| 2 | 0.0325 | -1.6669E-03 | -2.3607E-05 | 9.5918E-07 | -2.6409E-08 | 3.0588E-10 |
| 4 | 0.3973 | -1.2124E-04 | -3.083E-06 | -1.6891E-07 | 3.0946E-09 | -1.1695E-10 |
| 5 | 0.0179 | 1.9149E-05 | -1.7611E-06 | -5.922E-08 | -5.9614E-10 | -1.4531E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.419 | mm | 0.0665 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  16.67 mm and the rays meet; with the printed ones it is 16.67 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- `f`: Table 30 prints F 16.419 for this embodiment; the lens table gives 16.667, 1.5 percent more.
  The total length 29.709 follows, and so do the focal lengths of the single lenses within 0.7
  percent, except the weak fifth one. The 16.632 of embodiment 9 stood here before.
