# Miniature camera lens, 6 elements, 3.99 mm, f/2.41

- lens: US12461430B2/table-11
- source: US12461430B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.41
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.99 mm at f/2.41, with a
half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2589 behind surface 1, as printed in the patent.
- F-number 2.41 (focal length divided by entrance pupil diameter).
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3700 | 0.476 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.6569 | 0.1923 | air | asphere |
| 3 | -7.0124 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 8.7546 | 0.3994 | air | asphere |
| 5 | -8.1095 | 0.3169 | 1.64 / 23.5 | element 3, asphere |
| 6 | -12.7648 | 0.4 | air | asphere |
| 7 | -2.3513 | 0.58 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9212 | 0.06 | air | asphere |
| 9 | -59.0558 | 0.41 | 1.55 / 56.1 | element 5, asphere |
| 10 | -7.3620 | 0.0728 | air | asphere |
| 11 | -2.0693 | 0.43 | 1.54 / 55.8 | element 6, asphere |
| 12 | 2.2282 | 0.5564 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0074 | -3.0877E-03 | -3.7795E-03 | -1.6252E-03 | -4.7276E-04 | -1.0462E-04 | 3.2937E-05 | 5.4063E-05 | 6.091E-05 | 4.7898E-05 |
| 2 | 84.4872 | -1.7132E-02 | -4.1822E-03 | -1.0833E-03 | -1.1427E-04 | 5.5572E-05 | 5.3268E-05 | 2.2423E-05 | -4.6102E-06 | -1.8199E-05 |
| 3 | 10.0245 | 4.3228E-02 | 3.1955E-03 | 4.1342E-04 | 1.7791E-04 | 3.226E-05 | 3.1897E-05 | 4.3688E-05 | 4.8251E-05 | 4.5919E-05 |
| 4 | -79.9938 | 3.8797E-02 | 2.8996E-03 | 3.0366E-04 | 8.8672E-05 | 2.3846E-05 | 4.6021E-07 | 8.4164E-06 | 1.8298E-06 | 6.3516E-06 |
| 5 | 83.4797 | -1.1547E-01 | -2.7705E-03 | 8.5777E-05 | 7.5644E-05 | 2.4377E-06 | 5.2186E-06 | -1.631E-05 | 6.6658E-06 | -5.2308E-06 |
| 6 | 49.9585 | -1.4414E-01 | 3.6161E-03 | 2.2286E-03 | 1.9675E-04 | 1.4765E-04 | -6.0528E-06 | -1.1484E-06 | 1.4099E-06 | -1.4665E-06 |
| 7 | -24.641 | -7.1381E-02 | 2.6604E-02 | -5.8075E-03 | -6.8101E-04 | 1.3683E-03 | -1.4692E-04 | 5.5666E-05 | -9.147E-06 | -4.4027E-05 |
| 8 | -1.0767 | 7.8242E-01 | -6.9111E-02 | -4.9608E-03 | -6.0947E-03 | 7.8644E-03 | -3.3618E-03 | 1.8781E-03 | -2.9862E-04 | 6.3811E-04 |
| 9 | 90 | -3.774E-01 | 7.3622E-02 | -1.4823E-02 | 6.4722E-03 | -1.1729E-03 | -1.4577E-03 | 1.1339E-03 | -1.503E-03 | 1.0119E-03 |
| 10 | 12.803 | -1.8799E-01 | 1.1813E-01 | -2.6612E-02 | 8.9918E-03 | 9.4677E-04 | -3.3754E-05 | -7.319E-04 | -1.2895E-03 | 5.4966E-04 |
| 11 | -48.3857 | -9.3902E-02 | 1.6757E-01 | -6.1983E-02 | 7.7932E-03 | 3.3279E-03 | -6.0312E-03 | 3.5825E-03 | -7.0137E-04 | -8.6299E-04 |
| 12 | -0.7521 | -2.5078E+00 | 4.9046E-01 | -7.9277E-02 | 1.6229E-02 | 1.2413E-02 | 3.2152E-03 | 2.9986E-03 | -7.9674E-03 | 3.0349E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.0658 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.639 for 1.64 / 23.5 the focal length is 3.986 mm and the rays meet; with
  the printed ones it is 3.932 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
