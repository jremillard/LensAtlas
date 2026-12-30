# Wide-angle lens, 6 elements, 1.51 mm, f/1.9

- lens: US10042143B2/example-5
- source: US10042143B2
- example: Example 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 1.9
- half_field_deg: 67.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.51 mm at f/1.9, with a half field of 67.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 67.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.947 | 3.819 | 1.515 / 56.5 | element 1, asphere |
| 2 | 60.926 | 3.422 | air | asphere |
| 3 | 2.573 | 2.5 | 1.544 / 55.9 | element 2, asphere |
| 4 | 0.682 | 3.99 | air | asphere |
| 5 | 4.174 | 2.092 | 1.633 / 23.4 | element 3, asphere |
| 6 | 31.754 | 1.226 | air | asphere |
| 7 | infinity | -0.07 | air | stop |
| 8 | 3.093 | 1.002 | 1.515 / 56.5 | element 4, asphere |
| 9 | -1.846 | 0.05 | air | asphere |
| 10 | -1.879 | 0.4 | 1.650 / 21.5 | element 5, asphere |
| 11 | -144.886 | 0.439 | air | asphere |
| 12 | 2.210 | 2.5 | 1.515 / 56.5 | element 6, asphere |
| 13 | -1.979 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.4252 | 6.5262E-04 | -1.7997E-05 | 2.3287E-07 | -1.6954E-09 | 7.1795E-12 | -1.6643E-14 | 1.6526E-17 |
| 2 | 0 | 9.3806E-04 | 2.7661E-05 | -2.5889E-06 | 8.0726E-08 | -1.3046E-09 | 1.1368E-11 | -4.2056E-14 |
| 3 | -1.2318 | -2.8308E-03 | 8.8536E-05 | -6.3116E-06 | 2.0519E-07 | -2.9061E-09 | 1.5658E-11 | 0 |
| 4 | -1.0761 | 3.8617E-02 | -1.1602E-02 | 9.2601E-03 | -2.8593E-03 | 3.4535E-04 | -1.4886E-05 | -1.2354E-06 |
| 5 | 0.32543 | 8.1768E-03 | 3.0838E-03 | -1.7969E-03 | 7.0925E-04 | -1.6635E-04 | 2.1033E-05 | 0 |
| 6 | 89.999 | 1.6977E-02 | -4.684E-04 | -1.2078E-03 | 7.3746E-04 | -3.5064E-04 | 4.8271E-05 | 2.833E-07 |
| 8 | -2.8894 | 1.3954E-02 | -7.751E-03 | -8.8855E-02 | 2.4994E-01 | -4.6361E-01 | 2.8752E-01 | 0 |
| 9 | -7.3323 | -1.1623E-01 | -1.1945E-01 | 1.7524E-01 | -2.5634E-01 | 2.1327E-01 | -5.6061E-02 | 0 |
| 10 | -9.3765 | -1.9252E-01 | 1.2161E-01 | -1.1937E-01 | -2.4797E-03 | 1.5087E-01 | -6.9058E-02 | 0 |
| 11 | 90 | -1.0167E-01 | 1.6124E-01 | -1.47E-01 | 9.6538E-02 | -3.2914E-02 | 4.7323E-03 | 0 |
| 12 | -9.9554 | 8.0736E-03 | -3.7224E-03 | 1.6014E-03 | -6.4009E-04 | 1.2091E-04 | -7.417E-06 | 0 |
| 13 | -0.48007 | 5.443E-02 | -8.6031E-03 | 2.4383E-03 | -5.9825E-04 | 6.2784E-05 | -1.5117E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Three numbers of the table are misprinted and corrected here: K of surface 3 is printed as 1.2318
  (sign), A6 of surface 3 as 8.8536E-06 and A6 of surface 1 as -1.7997E-06 (power of ten).
  Embodiments 6 and 7 have the sign and the size used here, and only so do rays off the axis come
  through and meet, within 1 micrometer.
