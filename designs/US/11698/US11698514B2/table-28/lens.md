# Miniature camera lens, 6 elements, 5.99 mm, f/2.19

- lens: US11698514B2/table-28
- source: US11698514B2
- example: Table 28, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.19
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm at f/2.19, with a half field
of 22.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7412 behind surface 1, as printed in the patent.
- F-number 2.19 (focal length divided by entrance pupil diameter).
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5212 | 1.1596 | 1.55 / 56.1 | element 1, asphere |
| 2 | -12.7766 | 0.1272 | air | asphere |
| 3 | -9.6587 | 0.24 | 1.67 / 19.4 | element 2, asphere |
| 4 | 3.8402 | 0.6053 | air | asphere |
| 5 | -5.7648 | 0.2592 | 1.67 / 20.4 | element 3, asphere |
| 6 | -2.8484 | 0.0444 | air | asphere |
| 7 | -7.1512 | 0.24 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.1871 | 0.5944 | air | asphere |
| 9 | -8.7467 | 0.2748 | 1.55 / 56.1 | element 5, asphere |
| 10 | 21.7583 | 0.4613 | air | asphere |
| 11 | -20.0000 | 0.6867 | 1.64 / 23.5 | element 6, asphere |
| 12 | -20.0000 | 0.0776 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3052 | 1.0527E-02 | -1.6333E-02 | 5.4439E-02 | -8.1174E-02 | 6.6869E-02 | -2.4246E-02 | -2.1786E-03 | 4.4518E-03 | -1.0068E-03 |
| 2 | 26.3028 | -1.2643E-02 | 1.3887E-01 | -3.3289E-01 | 5.8318E-01 | -7.292E-01 | 6.0336E-01 | -3.1012E-01 | 8.8846E-02 | -1.0743E-02 |
| 3 | -38.4252 | -1.0965E-01 | 3.7011E-01 | -7.2554E-01 | 1.0948E+00 | -1.2641E+00 | 1.0435E+00 | -5.6393E-01 | 1.7605E-01 | -2.3759E-02 |
| 4 | -70.0653 | 2.5637E-02 | 5.3031E-02 | -2.7935E-01 | 1.016E+00 | -2.4162E+00 | 3.4757E+00 | -2.9485E+00 | 1.3601E+00 | -2.641E-01 |
| 5 | -10.6269 | -7.2133E-02 | -3.1106E-01 | 3.105E+00 | -1.665E+01 | 5.06E+01 | -9.5824E+01 | 1.1019E+02 | -7.0284E+01 | 1.9051E+01 |
| 6 | -86.2943 | -4.9001E-01 | 2.4686E+00 | -7.7795E+00 | 1.6959E+01 | -2.5836E+01 | 2.6878E+01 | -1.8845E+01 | 8.2739E+00 | -1.7145E+00 |
| 7 | -55.3499 | -4.0068E-01 | 1.4106E+00 | -3.0311E+00 | 2.4259E+00 | 6.6783E+00 | -2.1789E+01 | 2.6681E+01 | -1.588E+01 | 3.8373E+00 |
| 8 | -18.9997 | -2.7273E-01 | 6.5962E-01 | -1.5369E+00 | 3.3663E+00 | -5.1906E+00 | 5.5011E+00 | -3.8897E+00 | 1.629E+00 | -2.9953E-01 |
| 9 | 0 | -6.0115E-03 | -2.8502E-02 | 7.0429E-02 | -1.3782E-01 | 1.9206E-01 | -1.4896E-01 | 6.2881E-02 | -1.3664E-02 | 1.2013E-03 |
| 10 | 0 | -2.9974E-03 | 1.0502E-02 | -3.6998E-02 | 4.1937E-02 | -2.9026E-02 | 1.4515E-02 | -5.0739E-03 | 1.0359E-03 | -8.8926E-05 |
| 11 | -6.8572 | -4.5121E-02 | 3.5993E-02 | -8.0853E-03 | -6.9853E-03 | 5.9697E-03 | -2.0346E-03 | 3.6591E-04 | -3.4064E-05 | 1.2935E-06 |
| 12 | 0 | -7.6919E-02 | 4.3076E-02 | -2.5229E-02 | 1.3551E-02 | -6.0811E-03 | 1.8964E-03 | -3.7068E-04 | 4.0688E-05 | -1.8775E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.212 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.545 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5, 1.671 for 1.67 / 19.4, 1.667 for 1.67 / 20.4 the focal length is 5.96 mm
  and the rays meet; with the printed ones it is 5.793 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
