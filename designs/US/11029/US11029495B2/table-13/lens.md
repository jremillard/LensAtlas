# Miniature camera lens, 5 elements, 5.56 mm

- lens: US11029495B2/table-13
- source: US11029495B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.56 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3694 | 0.905 | 1.55 / 56.1 | element 1, asphere |
| 2 | -9.5153 | 0.06 | air | asphere |
| 3 | 4.5123 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.5656 | 0.3066 | air | asphere |
| 5 | infinity | 0.005 | air | stop |
| 6 | -79.7971 | 0.24 | 1.55 / 56.1 | element 3, asphere |
| 7 | 4.3318 | 1.2927 | air | asphere |
| 8 | -6.9617 | 0.5528 | 1.65 / 23.5 | element 4, asphere |
| 9 | -4.4877 | 0.1559 | air | asphere |
| 10 | -3.5652 | 0.33 | 1.54 / 55.8 | element 5, asphere |
| 11 | -29.4483 | 0.2588 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 13 | infinity | 0.3931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.149 | -5.4172E-03 | -4.6539E-02 | 1.3606E-01 | -2.6658E-01 | 2.4373E-01 | -3.7179E-02 | -1.3302E-01 | 1.1069E-01 | -2.8823E-02 |
| 2 | -40.8121 | -1.775E-02 | 3.8349E-01 | -1.0983E+00 | 1.6322E+00 | -1.1175E+00 | -2.7514E-01 | 1.0907E+00 | -7.4545E-01 | 1.7606E-01 |
| 3 | 14.441 | -1.516E-01 | 5.0575E-01 | -8.7047E-02 | -4.7523E+00 | 1.7942E+01 | -3.3972E+01 | 3.6779E+01 | -2.1643E+01 | 5.3753E+00 |
| 4 | 0.5159 | -1.2117E-01 | 9.7992E-01 | -6.412E+00 | 4.6801E+01 | -2.2186E+02 | 6.5254E+02 | -1.1497E+03 | 1.114E+03 | -4.5544E+02 |
| 6 | 99 | 2.8488E-01 | -8.5009E-01 | 9.5713E+00 | -6.5705E+01 | 2.8217E+02 | -7.6734E+02 | 1.2816E+03 | -1.1986E+03 | 4.8045E+02 |
| 7 | -7.4316 | 2.7818E-01 | 7.5363E-01 | -9.5185E+00 | 6.4996E+01 | -2.7412E+02 | 7.1846E+02 | -1.1408E+03 | 1.0039E+03 | -3.7544E+02 |
| 8 | 13.8082 | -4.1363E-02 | 2.4689E-01 | -6.9923E-01 | 1.0112E+00 | -8.6168E-01 | 4.4494E-01 | -1.355E-01 | 2.2351E-02 | -1.5447E-03 |
| 9 | -18.7382 | -1.1163E-01 | 7.3789E-02 | 8.6553E-03 | -1.0938E-01 | 1.1947E-01 | -6.9113E-02 | 2.4243E-02 | -4.7224E-03 | 3.8182E-04 |
| 10 | -16.4289 | -9.3521E-02 | -8.1453E-01 | 2.1171E+00 | -2.4469E+00 | 1.6082E+00 | -6.3783E-01 | 1.5169E-01 | -1.9987E-02 | 1.1243E-03 |
| 11 | -99 | -4.1453E-02 | -4.6732E-01 | 9.0508E-01 | -8.1452E-01 | 4.2803E-01 | -1.3894E-01 | 2.7489E-02 | -3.0409E-03 | 1.4406E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.103 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.8,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.563 mm
  and the rays meet; with the printed ones it is 5.467 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12.
