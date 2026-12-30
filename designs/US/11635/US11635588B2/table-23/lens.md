# Miniature camera lens, 6 elements, 4.9 mm, f/1.91

- lens: US11635588B2/table-23
- source: US11635588B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 1.91
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.9 mm at f/1.91, with a
half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6095 behind surface 1, as printed in the patent.
- F-number 1.91 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5926 | 0.8458 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.8910 | 0.1361 | air | asphere |
| 3 | 14.5993 | 0.25 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.5670 | 0.1868 | air | asphere |
| 5 | 5.0801 | 0.31 | 1.55 / 56.1 | element 3, asphere |
| 6 | 8.3078 | 0.3372 | air | asphere |
| 7 | 449.6183 | 0.2768 | 1.65 / 23.5 | element 4, asphere |
| 8 | 500.0000 | 0.4942 | air | asphere |
| 9 | -1621.8226 | 0.5661 | 1.67 / 20.4 | element 5, asphere |
| 10 | 795.1617 | 0.1779 | air | asphere |
| 11 | 2.8450 | 0.6647 | 1.64 / 55.7 | element 6, asphere |
| 12 | 1.5933 | 0.4263 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0141 | 2.2309E-03 | -1.6943E-02 | 7.1951E-02 | -1.8458E-01 | 2.9568E-01 | -2.9503E-01 | 1.7613E-01 | -5.7378E-02 | 7.6668E-03 |
| 2 | 0 | -3.3377E-02 | 1.5683E-02 | -9.1109E-02 | 2.6516E-01 | -4.9601E-01 | 5.8082E-01 | -4.1119E-01 | 1.6059E-01 | -2.6535E-02 |
| 3 | -69.4956 | -5.5499E-02 | 5.0121E-02 | -5.5728E-02 | 2.4456E-01 | -6.402E-01 | 9.5468E-01 | -8.1056E-01 | 3.6844E-01 | -6.9415E-02 |
| 4 | -2.9025 | -2.924E-02 | 1.1883E-01 | -2.7628E-01 | 8.3712E-01 | -1.5677E+00 | 1.7855E+00 | -1.1168E+00 | 2.9715E-01 | 9.0688E-03 |
| 5 | 4.2878 | -4.8712E-02 | -3.0931E-02 | 1.5783E-01 | -6.775E-01 | 1.6167E+00 | -2.4737E+00 | 2.3945E+00 | -1.3555E+00 | 3.4652E-01 |
| 6 | 1.0947 | -4.2411E-02 | -8.3271E-03 | 5.4335E-02 | -3.5478E-01 | 9.0995E-01 | -1.3935E+00 | 1.2723E+00 | -6.4375E-01 | 1.4007E-01 |
| 7 | 99 | -3.4651E-02 | -5.5043E-01 | 2.0625E+00 | -4.9801E+00 | 7.746E+00 | -7.7174E+00 | 4.7711E+00 | -1.6721E+00 | 2.5344E-01 |
| 8 | 99 | -6.7913E-03 | -3.7852E-01 | 8.5278E-01 | -1.2047E+00 | 1.086E+00 | -5.965E-01 | 1.9216E-01 | -3.3276E-02 | 2.3751E-03 |
| 9 | -98.9996 | 1.3945E-01 | -2.9658E-01 | 3.4347E-01 | -3.0239E-01 | 1.7611E-01 | -6.3712E-02 | 1.3727E-02 | -1.6093E-03 | 7.8838E-05 |
| 10 | -99 | 6.1062E-02 | -8.5415E-02 | 6.3914E-02 | -4.4658E-02 | 2.1502E-02 | -6.3226E-03 | 1.0945E-03 | -1.033E-04 | 4.1243E-06 |
| 11 | -0.9783 | -2.6708E-01 | 1.4398E-01 | -6.7888E-02 | 2.3894E-02 | -5.4365E-03 | 7.7328E-04 | -6.6889E-05 | 3.2432E-06 | -6.8172E-08 |
| 12 | -1.0037 | -2.7445E-01 | 1.7571E-01 | -9.4854E-02 | 3.503E-02 | -8.3561E-03 | 1.2573E-03 | -1.148E-04 | 5.7968E-06 | -1.2408E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.0196 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.646 for 1.65 / 23.5
  the focal length is 4.891 mm and the rays meet; with the printed ones it is 4.891 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- The patent prints A10 of surface 7 without the minus sign. With it the rays meet over nearly the
  whole field, without it they do not.
