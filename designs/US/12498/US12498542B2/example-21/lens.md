# Wide-angle lens, 14 elements, 14.56 mm, f/3.5

- lens: US12498542B2/example-21
- source: US12498542B2
- example: Example 21, TABLE-US-00072 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.56
- f_number: 3.5
- half_field_deg: 72.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements and 8 aspheric surfaces. The focal length is 14.56 mm at f/3.5, with a half field of
72.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.6979 | 2.3318 | 1.51633 / 64.14 | element 1 |
| 2 | 19.2901 | 8.2748 | air |  |
| 3 | 2328.9879 | 1.8101 | 1.82165 / 24.04 | element 2, asphere |
| 4 | 210.8889 | 2.7374 | air | asphere |
| 5 | -53.0304 | 1.4075 | 1.43875 / 94.66 | element 3 |
| 6 | 22.2919 | 5.384 | air |  |
| 7 | -38.5129 | 3.525 | 1.963 / 24.11 | element 4 |
| 8 | 211.2769 | 7.2238 | 1.6779 / 55.35 | element 5 |
| 9 | -28.4567 | 1.5307 | air |  |
| 10 | 26.3685 | 13.2384 | 1.82165 / 24.04 | element 6, asphere |
| 11 | 113.9076 | 9.2304 | air | asphere |
| 12 | infinity | 0.8113 | air | stop |
| 13 | -39.7573 | 1.3192 | 1.88202 / 37.22 | element 7, asphere |
| 14 | -27.2914 | 0.1228 | air | asphere |
| 15 | 47.9007 | 2.6451 | 1.497 / 81.54 | element 8 |
| 16 | -13.6127 | 0.6095 | 1.85478 / 24.8 | element 9 |
| 17 | -235.8595 | 0.1072 | air |  |
| 18 | -386.3795 | 1.5461 | 1.89286 / 20.36 | element 10 |
| 19 | -38.7874 | 0.8851 | 1.43875 / 94.66 | element 11 |
| 20 | -511.3926 | 0.1012 | air |  |
| 21 | 171.297 | 1.9952 | 1.43875 / 94.66 | element 12 |
| 22 | -31.7381 | 0.7105 | 1.6727 / 32.1 | element 13 |
| 23 | -135.3271 | 0.3781 | air |  |
| 24 | 55.266 | 3.2643 | 1.55332 / 71.68 | element 14, asphere |
| 25 | -45.9618 | 27.6135 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 78.567369 | 1.3042852E-19 | -6.9134979E-06 | -1.0885753E-06 | 1.4432784E-07 | 4.7009722E-09 | -1.109814E-09 | -7.240177E-12 |
| 4 | -810.44373 | -2.8023737E-19 | 2.2658286E-05 | -1.7124845E-06 | 1.6104726E-07 | 2.3467291E-09 | -7.0672871E-10 | 1.4062054E-12 |
| 10 | -0.05707278 | 4.3470177E-25 | 4.8629942E-06 | -1.5036258E-08 | -2.6136006E-09 | 1.7207157E-09 | -1.0204808E-10 | -1.6113837E-11 |
| 11 | 0.1649454 | -3.8985865E-23 | 8.7697005E-06 | 1.7163879E-07 | 9.0848965E-09 | -6.1128228E-09 | -4.9835155E-10 | 1.9237031E-10 |
| 13 | 0.0130454 | -1.8782679E-23 | -8.5613902E-05 | 8.0627591E-07 | -1.1222191E-06 | 3.1668276E-08 | 8.1970365E-10 | -4.5859393E-09 |
| 14 | -0.37290772 | 4.8583004E-24 | -1.0420834E-04 | 1.3845792E-08 | -4.847656E-07 | -1.2001436E-07 | 1.3456046E-08 | -1.666031E-09 |
| 24 | -2.3431704 | 9.5368852E-21 | -2.3218631E-05 | -8.223425E-07 | 1.2707932E-07 | 5.2119979E-09 | -9.1866079E-10 | -2.6330736E-11 |
| 25 | -4.1615601 | 2.4788029E-20 | 1.0392956E-07 | -7.8766143E-07 | 1.6959868E-08 | 2.6669118E-09 | -9.3635735E-11 | -6.6629525E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.2772507E-12 | 7.09369E-15 | -5.0655832E-15 | -5.3973666E-18 | 4.484242E-18 | 3.388287E-21 | -2.2814673E-21 |
| 4 | 8.1881438E-13 | 2.6677359E-15 | 8.3906998E-16 | -2.1923741E-17 | -2.9721024E-18 | 3.0228274E-20 | 2.9665189E-21 |
| 10 | 1.7769442E-12 | -6.6765939E-14 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.0987143E-11 | 7.2410746E-13 | 0 | 0 | 0 | 0 | 0 |
| 13 | 5.598813E-10 | -3.4463076E-11 | 0 | 0 | 0 | 0 | 0 |
| 14 | 2.5602303E-12 | -7.4185477E-12 | 0 | 0 | 0 | 0 | 0 |
| 24 | 7.5311345E-12 | 1.2422798E-13 | -4.3744325E-14 | -3.8617878E-16 | 1.4954532E-16 | 6.6850276E-19 | -2.9051956E-19 |
| 25 | 2.5002243E-13 | 1.0843096E-14 | -3.8246661E-16 | -1.110986E-17 | 3.3283571E-19 | 6.84108E-21 | -1.5056716E-22 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.404918E-24 | 6.1828676E-25 | 2.5476258E-28 | -6.8766924E-29 |
| 4 | -1.6665997E-23 | -1.3315037E-24 | 3.3230355E-27 | 2.295612E-28 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 |
| 24 | -5.8151658E-22 | 2.9786513E-22 | 1.9427683E-25 | -1.2514076E-25 |
| 25 | -2.2790276E-24 | 2.6110709E-26 | 3.0869703E-28 | 7.6318083E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.56 | mm | 0.0582 | printed | TABLE-US-00072 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.61 | mm | 0.11 | printed | TABLE-US-00072 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
