# Camera lens, 7 elements, f/2.29

- lens: US11092783B2/table-4
- source: US11092783B2
- example: Table 4, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 2.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It has 7
elements with 14 aspheric surfaces. The table gives 1.182 mm at f/2.29.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.0998 behind surface 8, as printed in the patent.
- Entrance pupil diameter 0.516.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7656 | 0.2 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.5682 | 0.8039 | air | asphere |
| 3 | -8.7139 | 0.566 | 1.67 / 20.3 | element 2, asphere |
| 4 | -10.7565 | 0.03 | air | asphere |
| 5 | 1.816 | 0.3443 | 1.67 / 20.3 | element 3, asphere |
| 6 | 1.346 | 0.03 | air | asphere |
| 7 | 0.8823 | 0.4475 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.4367 | 0.2246 | air | asphere |
| 9 | 2.1458 | 0.2 | 1.67 / 20.3 | element 5, asphere |
| 10 | 1.1898 | 0.0647 | air | asphere |
| 11 | 1.48 | 0.2 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.4 | 0.3042 | air | asphere |
| 13 | 1.2682 | 0.3771 | 1.55 / 56.1 | element 7, asphere |
| 14 | 1.9312 | 0.3714 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.8441 | -9.6388E-02 | 2.7647E-02 | 0 | 0 | 0 |
| 2 | -0.8848 | -1.2504E-01 | 2.278E-01 | 0 | 0 | 0 |
| 3 | 0 | -4.9214E-02 | -2.4138E-01 | 8.2005E-02 | 1.7018E-01 | 0 |
| 4 | 0 | -3.7817E-01 | 5.2581E-01 | -6.4127E-01 | 4.8083E-01 | 0 |
| 5 | -10 | -4.7982E-01 | 1.1694E+00 | -2.7158E+00 | 1.379E+00 | 0 |
| 6 | -4.7527 | 1.2319E-01 | 9.8085E-03 | -2.0124E+00 | 2.1905E+00 | 0 |
| 7 | -2.1605 | 5.145E-01 | -9.4407E-01 | 8.3033E-01 | 0 | 0 |
| 8 | -2.3814 | -2.3039E-01 | 4.3067E-01 | -2.181E-01 | 0 | 0 |
| 9 | -9.7958 | -6.0479E-01 | 1.2E+00 | -2.4522E+00 | 2.343E+00 | 0 |
| 10 | -6.0761 | 3.9004E-02 | 1.4386E-01 | -3.4025E-01 | 8.1873E-01 | 0 |
| 11 | -5.7594 | 1.9786E-02 | 8.0143E-01 | -2.1674E+00 | 2.8406E+00 | -1.5778E+00 |
| 12 | -10 | -8.5896E-04 | 6.4411E-01 | -2.4592E-01 | -3.1166E-01 | 0 |
| 13 | -7.1232 | -3.0011E-01 | 1.6941E-01 | -6.1868E-02 | 6.383E-03 | 0 |
| 14 | -1.3158 | -2.4703E-01 | 1.3387E-01 | -5.4132E-02 | 6.5796E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3263 | mm | 0.024 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.182 mm follows from the table. Table 6 of the patent prints 1.20 mm, 1.5 % more; its indices have two
  decimals only. The entrance pupil is 1.182 mm divided by the F-number of Table 6, 2.29.
