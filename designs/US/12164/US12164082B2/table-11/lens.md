# Wide-angle lens, 7 elements, 1.88 mm, f/2.8

- lens: US12164082B2/table-11
- source: US12164082B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.8
- half_field_deg: 60.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 1.88 mm at f/2.8, with a
half field of 60.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 60.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.0000 | 0.28 | 1.65 / 23.5 | element 1, asphere |
| 2 | 2.1949 | 0.356 | air | asphere |
| 3 | infinity | 0.0096 | air | stop |
| 4 | 3.4338 | 0.5989 | 1.55 / 56.1 | element 2, asphere |
| 5 | -9.6064 | 0.042 | air | asphere |
| 6 | 2.2789 | 0.25 | 1.67 / 20.4 | element 3, asphere |
| 7 | 1.8212 | 0.05 | air | asphere |
| 8 | 1.8971 | 0.9029 | 1.55 / 56.1 | element 4, asphere |
| 9 | -1.2774 | 0.04 | air | asphere |
| 10 | -2.3269 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 11 | -3.9972 | 0.0854 | air | asphere |
| 12 | 11.1957 | 0.28 | 1.65 / 23.5 | element 6, conic |
| 13 | 9.3624 | 0.0524 | air | conic |
| 14 | 0.6715 | 0.3018 | 1.54 / 55.9 | element 7, conic |
| 15 | 0.4947 | 0.5276 | air | conic |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.8481 | 3.6289E-01 | -3.8169E-01 | 3.3038E-01 | -1.7483E-01 | 3.9433E-02 | 0 | 0 |
| 2 | -39.6173 | 1.1027E+00 | -1.7347E+00 | 4.5318E+00 | -6.9807E+00 | 6.985E+00 | 0 | 0 |
| 4 | -40.9489 | 2.032E-01 | -2.8868E-01 | 0 | 0 | 0 | 0 | 0 |
| 5 | -43.5341 | -5.7271E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 6.358 | -5.2562E-01 | -3.1659E-01 | 2.5211E-01 | -2.8736E+00 | 5.969E+00 | -4.3596E+00 | 0 |
| 7 | -7.4684 | -1.7453E-01 | 2.4983E-01 | -9.6078E-01 | 9.554E-01 | -3.827E-01 | 0 | 0 |
| 8 | 1.7935 | -3.9026E-01 | 5.5129E-01 | -3.5839E-01 | -6.0411E-01 | 1.1961E+00 | -7.5086E-01 | 1.5657E-01 |
| 9 | -0.1473 | -6.3311E-01 | 2.1621E+00 | -3.6445E+00 | 3.5852E+00 | -1.6386E+00 | 7.003E-02 | 1.4717E-01 |
| 10 | 2.9201 | -7.0764E-01 | 2.7894E+00 | -4.79E+00 | 5.316E+00 | -3.7279E+00 | 1.4499E+00 | -2.3751E-01 |
| 11 | 4.5836 | 8.4061E-02 | -6.3482E-01 | 1.5693E+00 | -1.6061E+00 | 8.7825E-01 | -2.6365E-01 | 3.3717E-02 |
| 12 | -2.3012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -29.4346 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -0.8769 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | -2.2912 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.0212 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.884 mm
  and the rays meet; with the printed ones it is 1.865 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16.
- The patent prints zeros for all aspheric terms of the last two lenses. The rays of the field meet
  only within about 0.05 mm.
