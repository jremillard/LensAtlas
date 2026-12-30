# Miniature camera lens, 6 elements, 5.41 mm, f/1.88

- lens: US11668908B2/table-5
- source: US11668908B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 1.88
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.41 mm at f/1.88, with a half field
of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5872 behind surface 1, as printed in the patent.
- F-number 1.88 (focal length divided by entrance pupil diameter).
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0397 | 0.8608 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.3920 | 0.1112 | air | asphere |
| 3 | 10.4558 | 0.4054 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.1216 | 0.4195 | air | asphere |
| 5 | -64.9102 | 0.3914 | 1.55 / 56.1 | element 3, asphere |
| 6 | -53.5324 | 0.1966 | air | asphere |
| 7 | 179.9392 | 0.3506 | 1.67 / 20.4 | element 4, asphere |
| 8 | 67.4189 | 0.5624 | air | asphere |
| 9 | 13.9289 | 0.6141 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.2025 | 1.0153 | air | asphere |
| 11 | -4.9556 | 0.4798 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.2525 | 0.4676 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4733 | 3.7171E-02 | -6.5E-04 | -1.56E-03 | 4.397E-03 | -5.13E-03 | 3.816E-03 | -1.81E-03 | 4.93E-04 | -6.1E-05 |
| 2 | 0.4204 | -2.479E-02 | 2.0538E-02 | -6.4E-03 | -1.044E-02 | 2.1049E-02 | -1.894E-02 | 9.477E-03 | -2.51E-03 | 2.69E-04 |
| 3 | -10.7626 | -3.43E-02 | 3.5806E-02 | -1.255E-02 | -7.74E-03 | 2.2409E-02 | -2.285E-02 | 1.3028E-02 | -3.95E-03 | 4.9E-04 |
| 4 | -6.632 | -3.24E-03 | 2.9771E-02 | -1.986E-02 | 9.812E-03 | 3.1678E-02 | -8.074E-02 | 8.627E-02 | -4.495E-02 | 9.529E-03 |
| 5 | 27.7269 | -4.906E-02 | -5.073E-02 | 2.4192E-01 | -7.2372E-01 | 1.2969E+00 | -1.4451E+00 | 9.772E-01 | -3.6722E-01 | 5.9066E-02 |
| 6 | -95.5786 | -8.388E-02 | 2.6311E-02 | -2.141E-02 | 2.2662E-02 | -3.931E-02 | 4.0326E-02 | -2.345E-02 | 7.551E-03 | -1.03E-03 |
| 7 | 50 | -1.1989E-01 | 4.8388E-02 | -2.458E-02 | 3.8011E-02 | -5.706E-02 | 4.5412E-02 | -2.142E-02 | 6.019E-03 | -7.7E-04 |
| 8 | -99 | -9.839E-02 | 2.9387E-02 | -2.1E-03 | 1.852E-03 | -6.3E-03 | 4.632E-03 | -1.72E-03 | 3.77E-04 | -3.8E-05 |
| 9 | -98.862 | -2.009E-02 | -2.541E-02 | 1.9538E-02 | -1.454E-02 | 8.934E-03 | -3.61E-03 | 8.55E-04 | -1.1E-04 | 5.32E-06 |
| 10 | -4.1975 | 4.721E-03 | -2.033E-02 | 7.975E-03 | -2.48E-03 | 9.6E-04 | -2.6E-04 | 3.66E-05 | -2.6E-06 | 6.67E-08 |
| 11 | 0.015 | -7.315E-02 | 1.9571E-02 | -6.5E-04 | 4.5E-04 | 9.13E-05 | -8.6E-06 | 4.45E-07 | -1.2E-08 | 1.43E-10 |
| 12 | -15.5254 | -3.953E-02 | 9.358E-03 | -1.39E-03 | 1.41E-04 | -1.3E-05 | 1.15E-06 | -7.9E-08 | 3.2E-09 | -5.4E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0891 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.408 mm
  and the rays meet; with the printed ones it is 5.33 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.53 and f tan(half field) = 4.51 mm. The image height is 4.63
  mm.
