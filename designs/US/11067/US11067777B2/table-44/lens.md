# Miniature camera lens, 7 elements, 0.94 mm, f/2

- lens: US11067777B2/table-44
- source: US11067777B2
- example: Table 44, TABLE-US-00044 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.94
- f_number: 2
- half_field_deg: 66.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 0.94 mm at f/2, with a half field of
66.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 66.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.7471 | 0.3729 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.9337 | 2.7013 | air | asphere |
| 3 | 5.2783 | 0.7144 | 1.55 / 64.1 | element 2, asphere |
| 4 | -7.6363 | 0.0629 | air | asphere |
| 5 | -3.6283 | 0.2567 | 1.67 / 20.4 | element 3, asphere |
| 6 | -5.1152 | 0.036 | air | asphere |
| 7 | infinity | 0.0775 | air | stop |
| 8 | 1.7079 | 0.619 | 1.55 / 64.1 | element 4, asphere |
| 9 | -1.9637 | 0.4838 | air | asphere |
| 10 | -1.6379 | 0.23 | 1.67 / 20.4 | element 5, asphere |
| 11 | 6.7637 | 0.03 | air | asphere |
| 12 | 2.2315 | 0.5534 | 1.54 / 55.7 | element 6, asphere |
| 13 | -2.5082 | 0.5047 | air | asphere |
| 14 | 139.1335 | 0.23 | 1.67 / 20.4 | element 7, asphere |
| 15 | 9.6216 | 0.3273 | air | asphere |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 9.0231 | -6.5692E-03 | 6.2664E-05 | 1.3477E-05 | -4.5606E-07 | -3.565E-08 | 0 |
| 2 | -0.6116 | 5.0796E-03 | -1.5078E-02 | 1.1813E-02 | -4.0884E-03 | 2.1724E-05 | 0 |
| 3 | -28.7931 | -2.7414E-02 | -3.5146E-02 | -2.2329E-02 | 1.0617E-02 | 4.4228E-24 | 0 |
| 4 | 77.4302 | -4.3537E-03 | -4.332E-02 | -4.8095E-02 | 4.3622E-01 | 0 | 0 |
| 5 | -40.2447 | -1.8064E-02 | 7.5565E-03 | 7.8484E-02 | 2.9868E-01 | 0 | 0 |
| 6 | -56.2951 | 1.2704E-02 | -5.571E-03 | 1.8612E-01 | 7.5489E-02 | 0 | 0 |
| 8 | -1.0946 | -2.6471E-02 | -5.3383E-02 | 3.1618E-02 | 2.8483E-02 | 0 | 0 |
| 9 | 1.9271 | -1.024E-02 | -3.5852E-02 | 3.1558E-03 | 7.0322E-02 | 0 | 0 |
| 10 | 2.6332 | -2.3697E-03 | 1.0531E-01 | 1.1544E-01 | 3.1586E-01 | 0 | 0 |
| 11 | 60.7697 | 3.3597E-02 | 2.2291E-02 | 6.6648E-03 | -1.4269E-02 | 0 | 0 |
| 12 | 3.9455 | -3.0742E-02 | -1.8466E-02 | -1.6402E-02 | -2.0673E-02 | 0 | 0 |
| 13 | 3.3999 | -8.1153E-02 | 4.1905E-02 | 2.5951E-02 | 1.3855E-02 | 0 | 0 |
| 14 | 0.445 | -2.0225E-01 | -6.7602E-01 | 5.2265E-01 | -9.4443E-01 | 1.8758E+00 | -9.8445E-01 |
| 15 | 74.9201 | 1.3407E-01 | -8.273E-01 | 8.1065E-01 | -3.5203E-01 | 7.2084E-02 | -5.6781E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.94 | mm | 0.0138 | printed | TABLE-US-00044 or the text next to it |
| ih | image height of the chief ray, magnitude | 66.4 deg | 1.27 | mm | 0.0254 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7, 1.667 for 1.67 / 20.4
  the focal length is 0.9379 mm and the rays meet; with the printed ones it is 0.9316 mm. These
  finer indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
