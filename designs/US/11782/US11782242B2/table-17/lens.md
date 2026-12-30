# Miniature camera lens, 8 elements, 6.52 mm, f/1.69

- lens: US11782242B2/table-17
- source: US11782242B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.52
- f_number: 1.69
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.52 mm at f/1.69, with a
half field of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7447 behind surface 1, as printed in the patent.
- F-number 1.69 (focal length divided by entrance pupil diameter).
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8582 | 0.9289 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.0381 | 0.1668 | air | asphere |
| 3 | 5.4595 | 0.25 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.7013 | 0.2656 | air | asphere |
| 5 | 10.2146 | 0.3387 | 1.55 / 56.1 | element 3, asphere |
| 6 | 14.2829 | 0.2655 | air | asphere |
| 7 | -33.9270 | 0.58 | 1.57 / 37.3 | element 4, asphere |
| 8 | -8.5751 | 0.0935 | air | asphere |
| 9 | -16.0951 | 0.3461 | 1.68 / 19.2 | element 5, asphere |
| 10 | -2130.8451 | 0.5972 | air | asphere |
| 11 | 81.6122 | 0.5 | 1.57 / 37.3 | element 6, asphere |
| 12 | 575.6253 | 0.4546 | air | asphere |
| 13 | 3.4066 | 0.695 | 1.55 / 56.1 | element 7, asphere |
| 14 | 40.3144 | 0.9075 | air | asphere |
| 15 | -3.6219 | 0.5856 | 1.54 / 55.7 | element 8, asphere |
| 16 | 6.2241 | 0.1949 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.6873E-04 | -9.2546E-05 | 1.883E-04 | -1.0828E-04 | 3.6229E-05 | -7.5636E-06 | 9.6558E-07 | -8.6476E-08 | 0 |
| 2 | 0 | -7.6408E-03 | 3.252E-03 | -7.2007E-04 | 3.9091E-05 | 9.8343E-06 | -1.2508E-06 | 0 | 0 | 0 |
| 3 | 0 | -2.2117E-02 | 6.8569E-03 | 7.5719E-04 | -1.7294E-03 | 7.826E-04 | -1.683E-04 | 1.5067E-05 | 0 | 0 |
| 4 | 0 | -1.5488E-02 | 8.2047E-03 | -4.8738E-03 | 4.1744E-03 | -2.3225E-03 | 6.4231E-04 | -5.3812E-05 | -4.1618E-06 | 0 |
| 5 | -33.8213 | 1.1865E-03 | -2.8774E-03 | 3.6201E-03 | -5.2232E-03 | 5.4804E-03 | -3.3787E-03 | 1.2356E-03 | -2.3803E-04 | 1.8454E-05 |
| 6 | 0 | -5.6441E-03 | -5.8853E-04 | -7.8498E-03 | 1.4626E-02 | -1.4652E-02 | 8.9453E-03 | -3.2341E-03 | 6.4318E-04 | -5.4074E-05 |
| 7 | 0 | -6.7789E-03 | -9.8298E-03 | 6.0188E-03 | -7.0983E-03 | 5.6869E-03 | -3.2987E-03 | 1.2593E-03 | -2.7865E-04 | 2.6441E-05 |
| 8 | 0 | 2.0665E-02 | -8.4486E-02 | 1.0003E-01 | -8.5752E-02 | 5.0511E-02 | -1.9721E-02 | 4.8363E-03 | -6.7332E-04 | 4.0746E-05 |
| 9 | 0 | 1.0337E-02 | -9.103E-02 | 9.9546E-02 | -7.5897E-02 | 4.1049E-02 | -1.4792E-02 | 3.2992E-03 | -4.0476E-04 | 2.0582E-05 |
| 10 | 0 | -6.1757E-03 | -3.022E-02 | 2.5509E-02 | -1.4173E-02 | 5.6997E-03 | -1.5818E-03 | 2.7821E-04 | -2.7234E-05 | 1.1154E-06 |
| 11 | 0 | -8.4406E-03 | 4.1769E-03 | -3.0025E-03 | 1.1709E-03 | -3.435E-04 | 7.1711E-05 | -9.7825E-06 | 7.6354E-07 | -2.5212E-08 |
| 12 | 0 | -4.3045E-02 | 1.4859E-02 | -3.7048E-03 | 6.1323E-04 | -6.6153E-05 | 4.9148E-06 | -2.4611E-07 | 6.0662E-09 | 4.863E-12 |
| 13 | -11.4116 | 1.1208E-02 | -1.0345E-02 | 3.0802E-03 | -8.5758E-04 | 1.7087E-04 | -2.1956E-05 | 1.7289E-06 | -7.5036E-08 | 1.3621E-09 |
| 14 | 0 | 2.7696E-02 | -1.0041E-02 | 1.2554E-03 | -5.4511E-05 | -7.223E-06 | 1.4651E-06 | -1.1323E-07 | 4.2236E-09 | -6.2136E-11 |
| 15 | -2.412 | -7.9927E-03 | 4.2652E-04 | 2.4786E-04 | -4.1108E-05 | 3.0273E-06 | -1.2615E-07 | 3.0783E-09 | -4.1205E-11 | 2.3487E-13 |
| 16 | 0 | -2.1805E-02 | 3.5075E-03 | -5.0527E-04 | 5.3464E-05 | -3.8203E-06 | 1.7369E-07 | -4.7628E-09 | 7.1568E-11 | -4.5208E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.52 | mm | 0.091 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 37.3, 1.678 for 1.68 / 19.2 the focal length is 6.523 mm
  and the rays meet; with the printed ones it is 6.438 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
