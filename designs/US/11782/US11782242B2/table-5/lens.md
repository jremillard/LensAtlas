# Miniature camera lens, 8 elements, 6.64 mm, f/1.73

- lens: US11782242B2/table-5
- source: US11782242B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.64
- f_number: 1.73
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 6.64 mm at f/1.73, with a
half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7574 behind surface 1, as printed in the patent.
- F-number 1.73 (focal length divided by entrance pupil diameter).
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8196 | 0.9018 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.5541 | 0.2183 | air | asphere |
| 3 | 5.6379 | 0.2685 | 1.68 / 19.2 | element 2, asphere |
| 4 | 3.4597 | 0.3112 | air | asphere |
| 5 | 12.0742 | 0.3796 | 1.55 / 56.1 | element 3, asphere |
| 6 | 36.9529 | 0.3371 | air | asphere |
| 7 | -13.0223 | 0.5719 | 1.57 / 37.3 | element 4, asphere |
| 8 | -13.8634 | 0.1141 | air | asphere |
| 9 | 31.0464 | 0.3 | 1.68 / 19.2 | element 5, asphere |
| 10 | 23.6901 | 0.508 | air | asphere |
| 11 | 136.2181 | 0.4302 | 1.57 / 37.3 | element 6, asphere |
| 12 | -104.9822 | 0.5079 | air | asphere |
| 13 | 3.7096 | 0.695 | 1.55 / 56.1 | element 7, asphere |
| 14 | 187.8586 | 0.9754 | air | asphere |
| 15 | -3.5809 | 0.5102 | 1.54 / 55.7 | element 8, asphere |
| 16 | 6.3477 | 0.1807 | air | asphere |
| 17 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0132 | 5.1292E-04 | 4.4603E-04 | -7.6095E-04 | 9.4688E-04 | -6.9795E-04 | 3.135E-04 | -8.4261E-05 | 1.2425E-05 | -7.8012E-07 |
| 2 | 7.6455 | -5.6335E-03 | 2.4872E-03 | 1.2071E-03 | -2.8972E-03 | 2.3481E-03 | -1.0841E-03 | 2.9575E-04 | -4.4327E-05 | 2.8113E-06 |
| 3 | 0.8075 | -2.5326E-02 | 1.0815E-02 | 2.3647E-04 | -4.7995E-03 | 4.4733E-03 | -2.2827E-03 | 6.9123E-04 | -1.1555E-04 | 8.206E-06 |
| 4 | 0.1515 | -2.0405E-02 | 1.0249E-02 | -1.321E-03 | -5.9998E-04 | -5.0323E-04 | 1.2566E-03 | -8.1052E-04 | 2.3676E-04 | -2.6932E-05 |
| 5 | -29.8677 | 1.1735E-03 | -5.837E-03 | 1.4116E-02 | -2.0971E-02 | 1.9013E-02 | -1.0486E-02 | 3.4917E-03 | -6.4039E-04 | 4.9953E-05 |
| 6 | 99 | -3.7594E-03 | -2.1243E-03 | 5.331E-04 | -7.8545E-04 | 1.0417E-03 | -8.5956E-04 | 4.6268E-04 | -1.3051E-04 | 1.4727E-05 |
| 7 | 47.5405 | -7.5795E-03 | -1.4161E-02 | 2.2159E-02 | -3.064E-02 | 2.5305E-02 | -1.3155E-02 | 4.1488E-03 | -7.1379E-04 | 4.9274E-05 |
| 8 | 9.3699 | 2.9239E-03 | -6.2418E-02 | 7.9588E-02 | -6.6445E-02 | 3.5952E-02 | -1.2804E-02 | 2.9353E-03 | -3.9521E-04 | 2.3744E-05 |
| 9 | -34.4981 | 4.3863E-03 | -7.9288E-02 | 8.0683E-02 | -5.0028E-02 | 1.9589E-02 | -4.7332E-03 | 6.7515E-04 | -5.0568E-05 | 1.4263E-06 |
| 10 | -29.4825 | 3.5739E-03 | -4.4858E-02 | 3.7281E-02 | -1.9311E-02 | 6.5582E-03 | -1.4349E-03 | 1.9342E-04 | -1.4354E-05 | 4.3615E-07 |
| 11 | -99 | -8.4502E-03 | 7.032E-04 | -4.9251E-04 | 3.9195E-04 | -1.9933E-04 | 5.1897E-05 | -7.663E-06 | 6.244E-07 | -2.1539E-08 |
| 12 | 99 | -4.4186E-02 | 1.4689E-02 | -4.5014E-03 | 1.3756E-03 | -3.2765E-04 | 4.9515E-05 | -4.2704E-06 | 1.8584E-07 | -2.9756E-09 |
| 13 | -11.2195 | 5.621E-03 | -6.7797E-03 | 1.7687E-03 | -4.557E-04 | 8.7738E-05 | -1.1397E-05 | 9.3806E-07 | -4.2958E-08 | 8.1851E-10 |
| 14 | -99 | 2.4848E-02 | -8.379E-03 | 1.0626E-03 | -5.9914E-05 | -3.3812E-06 | 9.6077E-07 | -7.8323E-08 | 2.9578E-09 | -4.3581E-11 |
| 15 | -2.4427 | -9.1119E-03 | 8.7905E-04 | 1.7877E-04 | -3.6596E-05 | 2.9783E-06 | -1.3598E-07 | 3.6548E-09 | -5.4228E-11 | 3.4343E-13 |
| 16 | 0.0464 | -2.24E-02 | 3.6766E-03 | -5.2183E-04 | 5.2495E-05 | -3.5446E-06 | 1.54E-07 | -4.0989E-09 | 6.0855E-11 | -3.8796E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.64 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.567 for 1.57 / 37.3, 1.678 for 1.68 / 19.2 the focal length is 6.635 mm
  and the rays meet; with the printed ones it is 6.545 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
