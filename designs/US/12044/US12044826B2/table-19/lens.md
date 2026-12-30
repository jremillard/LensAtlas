# Miniature camera lens, 5 elements, 5.04 mm, f/2.03

- lens: US12044826B2/table-19
- source: US12044826B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 2.03
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.04 mm at f/2.03, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4246 behind surface 1, as printed in the patent.
- F-number 2.03 (focal length divided by entrance pupil diameter).
- Half field: 41.4 degrees.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9961 | 0.6791 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.6590 | 0.1626 | air | asphere |
| 3 | -66.4409 | 0.2614 | 1.67 / 19.2 | element 2, asphere |
| 4 | 6.7546 | 0.3846 | air | asphere |
| 5 | -18.6094 | 0.6085 | 1.57 / 38.0 | element 3, asphere |
| 6 | -6.3209 | 1.0215 | air | asphere |
| 7 | 21.6827 | 0.7347 | 1.55 / 56.1 | element 4, asphere |
| 8 | -4.6515 | 0.8057 | air | asphere |
| 9 | 4.7288 | 0.4 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.3686 | 0.4153 | air | asphere |
| 11 | infinity | 0.2963 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.291018 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1485 | 5.3915E-03 | -3.1414E-03 | 2.7012E-02 | -7.3085E-02 | 1.1719E-01 | -1.1371E-01 | 6.5473E-02 | -2.0604E-02 | 2.6999E-03 |
| 2 | 18.2522 | -2.9336E-02 | 2.2835E-02 | -4.0098E-02 | 1.2886E-01 | -2.8635E-01 | 3.8026E-01 | -2.9733E-01 | 1.2613E-01 | -2.2365E-02 |
| 3 | -99 | -4.0418E-02 | 6.488E-02 | -3.6517E-03 | -8.8688E-02 | 1.5766E-01 | -1.5371E-01 | 9.0964E-02 | -2.9652E-02 | 4.0716E-03 |
| 4 | 15.6963 | -2.4571E-02 | 5.5004E-02 | 1.4741E-02 | -1.2131E-01 | 2.0202E-01 | -2.0483E-01 | 1.4569E-01 | -6.8602E-02 | 1.6585E-02 |
| 5 | 86.6142 | -6.4868E-02 | -9.0433E-03 | 5.2027E-02 | -2.5265E-01 | 6.1777E-01 | -9.2216E-01 | 8.2421E-01 | -4.0833E-01 | 8.7196E-02 |
| 6 | -9.4556 | -5.0859E-02 | -1.3438E-02 | 2.9494E-02 | -5.5575E-02 | 6.2908E-02 | -4.5922E-02 | 2.1722E-02 | -6.2382E-03 | 8.7198E-04 |
| 7 | -81.5933 | -3.0659E-03 | -1.534E-02 | 1.2949E-02 | -1.085E-02 | 6.0436E-03 | -2.1354E-03 | 4.5033E-04 | -5.0562E-05 | 2.3082E-06 |
| 8 | -0.4567 | 9.6923E-03 | -8.372E-03 | 4.5404E-03 | -2.2595E-03 | 8.6869E-04 | -2.1245E-04 | 3.0818E-05 | -2.4171E-06 | 7.8967E-08 |
| 9 | -99 | -1.616E-01 | 6.0164E-02 | -1.4101E-02 | 2.7256E-03 | -4.2065E-04 | 4.5552E-05 | -3.1167E-06 | 1.1986E-07 | -1.9727E-09 |
| 10 | -6.6067 | -6.493E-02 | 2.3239E-02 | -5.7014E-03 | 1.0018E-03 | -1.2406E-04 | 1.0395E-05 | -5.5559E-07 | 1.6986E-08 | -2.2494E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.117 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3705 for the last distance. There the rays do not meet: they come together
  0.291 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 38.0, 1.671 for 1.67 / 19.2 the focal length is 5.034 mm
  and the rays meet; with the printed ones it is 4.933 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
