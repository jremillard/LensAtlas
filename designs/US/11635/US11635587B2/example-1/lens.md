# Miniature camera lens, 7 elements, 5.99 mm, f/1.85

- lens: US11635587B2/example-1
- source: US11635587B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.85
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 5.99 mm at f/1.85, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.746 | air | stop |
| 2 | 2.0200 | 0.8927 | 1.544 / 55.93 | element 1, asphere |
| 3 | 6.8631 | 0.0606 | air | asphere |
| 4 | 13.7704 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 5.5147 | 0.4194 | air | asphere |
| 6 | 12.8088 | 0.3037 | 1.671 / 19.24 | element 3, asphere |
| 7 | 10.9872 | 0.2674 | air | asphere |
| 8 | 43.8565 | 0.371 | 1.544 / 55.93 | element 4, asphere |
| 9 | -29.9920 | 0.3436 | air | asphere |
| 10 | infinity | 0.4133 | 1.614 / 25.59 | element 5, asphere |
| 11 | infinity | 0.4815 | air | asphere |
| 12 | 8.0376 | 0.5157 | 1.535 / 55.69 | element 6, asphere |
| 13 | -11.2188 | 0.6195 | air | asphere |
| 14 | -18.2021 | 0.6402 | 1.535 / 55.69 | element 7, asphere |
| 15 | 2.4793 | 0.45 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.4189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.189739 | -3.403957E-02 | 1.339093E-01 | -2.679514E-01 | 3.331874E-01 | -2.630081E-01 | 1.322542E-01 | -4.107038E-02 | 7.187197E-03 | -5.451942E-04 |
| 3 | -10.04923 | -1.445157E-02 | -5.327979E-02 | 1.790552E-01 | -2.63755E-01 | 2.301107E-01 | -1.253997E-01 | 4.240644E-02 | -8.223618E-03 | 6.98618E-04 |
| 4 | 0 | -1.943312E-02 | -2.849413E-02 | 1.950621E-01 | -3.651538E-01 | 3.859427E-01 | -2.486261E-01 | 9.703402E-02 | -2.103989E-02 | 1.938348E-03 |
| 5 | 0 | -9.347567E-03 | 9.128225E-02 | -1.753665E-01 | 2.619365E-01 | -2.583123E-01 | 1.620674E-01 | -5.859297E-02 | 9.911676E-03 | -2.350152E-04 |
| 6 | 0 | 7.131241E-03 | -2.891398E-01 | 1.004019E+00 | -2.105216E+00 | 2.754117E+00 | -2.266826E+00 | 1.1397E+00 | -3.195175E-01 | 3.830912E-02 |
| 7 | 0 | -5.016306E-02 | 8.871529E-02 | -2.88965E-01 | 5.424434E-01 | -6.27003E-01 | 4.520646E-01 | -1.977791E-01 | 4.807883E-02 | -4.973947E-03 |
| 8 | 0 | 1.076671E-02 | -7.765582E-02 | 1.07023E-01 | -9.144181E-02 | 5.049119E-02 | -1.727036E-02 | 3.501469E-03 | -3.848544E-04 | 1.745E-05 |
| 9 | 0 | 3.781598E-02 | -1.153633E-01 | 1.334181E-01 | -9.872242E-02 | 4.777827E-02 | -1.44681E-02 | 2.618651E-03 | -2.587961E-04 | 1.074579E-05 |
| 10 | 0 | 6.180126E-02 | -1.239703E-01 | 1.063273E-01 | -5.777258E-02 | 2.017964E-02 | -4.43258E-03 | 5.867283E-04 | -4.248196E-05 | 1.284399E-06 |
| 11 | 0 | 4.191225E-02 | -8.074851E-02 | 5.505381E-02 | -2.239962E-02 | 5.878898E-03 | -9.888127E-04 | 1.020781E-04 | -5.861663E-06 | 1.429945E-07 |
| 12 | 0 | 3.944219E-02 | -4.602305E-02 | 2.158792E-02 | -7.09231E-03 | 1.624919E-03 | -2.489823E-04 | 2.38448E-05 | -1.269815E-06 | 2.843021E-08 |
| 13 | 0 | 3.790054E-02 | -2.833472E-02 | 1.178912E-02 | -2.966539E-03 | 4.617888E-04 | -4.482551E-05 | 2.610423E-06 | -8.171509E-08 | 1.023464E-09 |
| 14 | 0 | -1.09489E-01 | 3.113214E-02 | -1.666118E-03 | -7.889285E-04 | 1.911197E-04 | -2.012228E-05 | 1.153222E-06 | -3.510512E-08 | 4.461858E-10 |
| 15 | -10.73273 | -5.443553E-02 | 1.641538E-02 | -2.967208E-03 | 3.437877E-04 | -2.780548E-05 | 1.621601E-06 | -6.847407E-08 | 1.937668E-09 | -2.68316E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
