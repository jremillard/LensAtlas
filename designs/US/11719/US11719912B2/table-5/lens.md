# Wide-angle lens, 6 elements, 2.82 mm, f/2.53

- lens: US11719912B2/table-5
- source: US11719912B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.53
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.82 mm at f/1.12, with a half field of
65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.53 (focal length divided by entrance pupil diameter).
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.7369 | 0.65 | 1.54 / 55.9 | element 1, asphere |
| 2 | 2.3664 | 1.0579 | air | asphere |
| 3 | 8.9194 | 1.3071 | 1.65 / 23.5 | element 2, asphere |
| 4 | -35.4706 | 0.3357 | air | asphere |
| 5 | infinity | -0.1075 | air | stop |
| 6 | 2.1938 | 0.8525 | 1.55 / 56.1 | element 3, asphere |
| 7 | -6.1662 | 0.1789 | air | asphere |
| 8 | -18.2251 | 0.41 | 1.67 / 20.3 | element 4, asphere |
| 9 | 3.8960 | 0.051 | air | asphere |
| 10 | 4.1940 | 1.1313 | 1.55 / 56.1 | element 5, asphere |
| 11 | -3.1687 | 0.9058 | air | asphere |
| 12 | 3.1238 | 0.5872 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.3462 | 0.6301 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 44.5047 | 2.7028E-02 | -6.3171E-03 | 1.2887E-03 | -2.0923E-04 | 2.2748E-05 | -1.3927E-06 | 3.594E-08 |
| 2 | -0.9831 | 4.4855E-02 | -2.1489E-03 | 1.0154E-02 | -1.3807E-02 | 9.7349E-03 | -3.4894E-03 | 4.5183E-04 |
| 3 | -53.5899 | -2.8257E-02 | -1.2789E-02 | 1.0141E-02 | -1.0258E-02 | 3.8319E-03 | 2.0943E-04 | -2.0485E-04 |
| 4 | -80 | -6.1988E-02 | 3.0921E-03 | 1.4888E-01 | -3.7361E-01 | 5.0683E-01 | -3.5253E-01 | 1.0259E-01 |
| 6 | -0.5871 | -2.51E-02 | 4.8202E-02 | -4.9794E-02 | 1.8544E-01 | -3.2739E-01 | 2.9504E-01 | -9.6979E-02 |
| 7 | -22.3617 | -1.8568E-01 | 6.9733E-03 | 2.9752E-01 | -6.2949E-01 | 8.6803E-01 | -6.8477E-01 | 2.5122E-01 |
| 8 | -60.8933 | -2.9173E-01 | -3.2332E-02 | 2.8483E-01 | -2.5299E-02 | -4.3775E-01 | 4.552E-01 | -1.416E-01 |
| 9 | -21.8775 | -8.1832E-02 | -1.8566E-01 | 6.3197E-01 | -7.5369E-01 | 4.7624E-01 | -1.5743E-01 | 2.136E-02 |
| 10 | -38.0669 | 2.9123E-02 | -2.3822E-01 | 4.9138E-01 | -5.2831E-01 | 3.1484E-01 | -9.8496E-02 | 1.2741E-02 |
| 11 | 0.396 | -3.1771E-02 | 3.4783E-02 | -4.2394E-02 | 3.2705E-02 | -1.6137E-02 | 4.4186E-03 | -4.617E-04 |
| 12 | -25.3712 | -1.1314E-01 | -5.0513E-02 | 7.6884E-02 | -4.6459E-02 | 1.5063E-02 | -2.4284E-03 | 1.5286E-04 |
| 13 | -2.6968 | -1.3597E-01 | 6.3418E-02 | -2.0913E-02 | 4.5225E-03 | -6.2768E-04 | 4.9612E-05 | -1.6677E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0565 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 65 deg | 3.03 | mm | 0.0606 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.3 the focal length is 2.824 mm and the rays meet; with
  the printed ones it is 2.771 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
