# Miniature camera lens, 6 elements, 5.41 mm, f/1.85

- lens: US11668908B2/table-1
- source: US11668908B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 1.85
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.41 mm at f/1.85, with a half field
of 40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.608 behind surface 1, as printed in the patent.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0455 | 0.9091 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.8160 | 0.03 | air | asphere |
| 3 | 8.6243 | 0.435 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.1257 | 0.4772 | air | asphere |
| 5 | -16.3294 | 0.4019 | 1.55 / 56.1 | element 3, asphere |
| 6 | -16.2577 | 0.1618 | air | asphere |
| 7 | -85.7588 | 0.35 | 1.67 / 20.4 | element 4, asphere |
| 8 | 103.8418 | 0.5549 | air | asphere |
| 9 | 12.4791 | 0.6539 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.2645 | 0.9559 | air | asphere |
| 11 | -4.6621 | 0.4872 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.1447 | 0.4626 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4565 | 3.7097E-02 | -8.5E-04 | 1.04E-04 | 1.381E-03 | -1.71E-03 | 1.414E-03 | -7.8E-04 | 2.49E-04 | -3.7E-05 |
| 2 | -7.607 | -5.216E-02 | 8.2185E-02 | -9.342E-02 | 8.2094E-02 | -5.193E-02 | 2.1961E-02 | -5.84E-03 | 9.26E-04 | -8.1E-05 |
| 3 | -20.1005 | -4.721E-02 | 7.5134E-02 | -7.701E-02 | 6.1754E-02 | -3.167E-02 | 7.994E-03 | 5.69E-04 | -7.6E-04 | 1.12E-04 |
| 4 | -5.9963 | 6.271E-03 | 2.1105E-02 | -2.444E-02 | 1.1588E-02 | 5.8936E-02 | -1.3941E-01 | 1.4173E-01 | -7.086E-02 | 1.4403E-02 |
| 5 | -90.2531 | -4.025E-02 | -5.508E-02 | 2.1681E-01 | -6.2691E-01 | 1.1069E+00 | -1.2281E+00 | 8.3137E-01 | -3.1377E-01 | 5.0819E-02 |
| 6 | -42.8198 | -8.723E-02 | 3.6803E-02 | -2.959E-02 | 1.1216E-02 | 6.89E-04 | -1.575E-02 | 1.813E-02 | -8.17E-03 | 1.365E-03 |
| 7 | -99 | -1.3175E-01 | 6.902E-02 | -3.476E-02 | 3.3828E-02 | -4.477E-02 | 2.9281E-02 | -9.35E-03 | 1.553E-03 | -1.4E-04 |
| 8 | -99 | -1.0388E-01 | 4.4395E-02 | -1.811E-02 | 1.8827E-02 | -2.168E-02 | 1.3633E-02 | -4.75E-03 | 9.16E-04 | -7.7E-05 |
| 9 | -96.8031 | -2.094E-02 | -2.465E-02 | 2.0819E-02 | -1.44E-02 | 7.972E-03 | -3.06E-03 | 7.1E-04 | -8.7E-05 | 4.31E-06 |
| 10 | -4.4313 | 2.244E-03 | -2.06E-02 | 9.501E-03 | -2.83E-03 | 8.22E-04 | -1.8E-04 | 2.26E-05 | -1.4E-06 | 3.26E-08 |
| 11 | 0.0354 | -8.697E-02 | 2.8155E-02 | -3.41E-03 | 1.57E-04 | -1.6E-07 | 6.38E-07 | -1.4E-07 | 8.58E-09 | -1.8E-10 |
| 12 | -18.4131 | -4.329E-02 | 1.1532E-02 | -2.11E-03 | 3.08E-04 | -3.9E-05 | 3.87E-06 | -2.5E-07 | 9.37E-09 | -1.5E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0888 | printed | TABLE-US-00001 or the text next to it |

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
  its Table 19: TTL f / (ImgH EPD) = 2.43 and f tan(half field) = 4.63 mm. The image height is 4.74
  mm.
