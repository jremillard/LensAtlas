# Miniature camera lens, 7 elements, 1.77 mm, f/1.65

- lens: US11067777B2/table-17
- source: US11067777B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.65
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 1.77 mm at f/1.65, with a half field
of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.65 (focal length divided by entrance pupil diameter).
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3370 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 1.1202 | 1.9335 | air | asphere |
| 3 | 1.7766 | 0.3255 | 1.55 / 64.1 | element 2, asphere |
| 4 | 2.6875 | 0.3721 | air | asphere |
| 5 | -6.1625 | 0.239 | 1.67 / 20.4 | element 3, asphere |
| 6 | -12.4059 | 0.2456 | air | asphere |
| 7 | infinity | -0.2266 | air | stop |
| 8 | 2.3197 | 0.6872 | 1.55 / 64.1 | element 4, asphere |
| 9 | -2.7036 | 0.5571 | air | asphere |
| 10 | 3.4791 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 11 | 1.9070 | 0.1335 | air | asphere |
| 12 | 4.6970 | 1.2182 | 1.54 / 55.7 | element 6, asphere |
| 13 | -1.4966 | 0.3868 | air | asphere |
| 14 | -3.2147 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 15 | 4.0330 | 0.8681 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -24.3272 | 6.8267E-04 | -4.4138E-05 | -1.1921E-05 | 1.4366E-06 | -3.565E-08 |
| 2 | -0.8336 | -7.7091E-03 | 7.5611E-03 | 1.2424E-03 | -6.7543E-05 | 2.1724E-05 |
| 3 | 0.1306 | -4.6831E-03 | -1.0896E-02 | -7.3305E-04 | -9.3674E-03 | 0 |
| 4 | 1.1466 | 9.885E-03 | -6.0073E-03 | -1.7746E-02 | -7.9165E-03 | 0 |
| 5 | 10.5504 | -6.5796E-03 | -1.5266E-02 | -1.9806E-02 | 3.7757E-03 | 0 |
| 6 | -87.7995 | 1.2053E-02 | -1.251E-02 | -2.3681E-04 | -4.2086E-03 | 0 |
| 8 | 0.8547 | -4.6173E-03 | 2.9038E-03 | 0 | 0 | 0 |
| 9 | 1.2367 | -2.1963E-02 | 2.01E-02 | 1.2274E-02 | -3.9201E-03 | 0 |
| 10 | -53.2697 | -1.2372E-01 | 3.0546E-02 | -1.2989E-02 | -9.1424E-03 | 0 |
| 11 | -14.9712 | -7.3274E-02 | 5.8009E-02 | -2.3956E-02 | 3.5057E-03 | 0 |
| 12 | -99 | -1.1194E-02 | 9.3777E-03 | -7.5203E-05 | -2.2685E-03 | 0 |
| 13 | -3.3308 | -8.0365E-03 | -1.3992E-02 | -6.2508E-04 | 5.2142E-04 | 0 |
| 14 | 0.6322 | -2.5506E-02 | -4.2679E-02 | 1.0714E-02 | 1.7708E-04 | 0 |
| 15 | 0 | -8.1195E-02 | 9.3658E-03 | -1.9208E-04 | -1.7325E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.0274 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 75 deg | 3 | mm | 0.06 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.535 for 1.54 / 55.7 the focal length is
  1.766 mm and the rays meet; with the printed ones it is 1.749 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12, 13, 14.
