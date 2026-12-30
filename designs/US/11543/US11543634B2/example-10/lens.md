# Miniature camera lens, 7 elements, 6.24 mm, f/1.86

- lens: US11543634B2/example-10
- source: US11543634B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 1.86
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 6.24 mm at f/1.86, with a
half field of 23.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7934 | air | 0 in the patent, stop |
| 2 | 1.9044 | 1.2435 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -11.9401 | 0.03 | air | 2 in the patent, asphere |
| 4 | 48.9039 | 0.24 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.4581 | 0.0403 | air | 4 in the patent, asphere |
| 6 | 2.0195 | 0.2668 | 1.65 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.4758 | 0.3956 | air | 6 in the patent, asphere |
| 8 | 12.0682 | 0.24 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 4.1631 | 0.4664 | air | 8 in the patent, asphere |
| 10 | 4211.8285 | 0.3662 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -10.8628 | 0.7385 | air | 10 in the patent, asphere |
| 12 | 4.2561 | 0.2863 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 3.716 | 0.5237 | air | 12 in the patent, asphere |
| 14 | -4.8102 | 0.4128 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | -308.2778 | 0.392 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.298 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0035 | -2.3677E-03 | -1.7845E-03 | 2.9817E-03 | -5.3096E-03 | 5.2651E-03 | -3.2698E-03 | 1.2138E-03 | -2.5023E-04 | 2.1653E-05 |
| 3 | -1.9887 | -2.4661E-02 | 4.9004E-02 | -4.6254E-02 | 2.9486E-02 | -1.1066E-02 | 1.1767E-03 | 7.7776E-04 | -3.1811E-04 | 3.7187E-05 |
| 4 | 98.9167 | -4.3431E-02 | 5.9041E-02 | -5.5971E-02 | 3.3268E-02 | -1.8274E-03 | -1.2162E-02 | 8.3525E-03 | -2.3718E-03 | 2.5616E-04 |
| 5 | 0.0475 | -1.6523E-01 | 1.7192E-01 | -3.0894E-01 | 3.9086E-01 | -2.4078E-01 | 2.2683E-02 | 5.3471E-02 | -2.7593E-02 | 4.2772E-03 |
| 6 | -0.0506 | -1.732E-01 | 1.422E-01 | -2.4309E-01 | 2.4655E-01 | 6.4523E-02 | -3.6396E-01 | 3.1879E-01 | -1.2002E-01 | 1.714E-02 |
| 7 | -1.2192 | -5.572E-03 | 2.721E-02 | -7.1613E-02 | 3.2406E-01 | -6.3116E-01 | 8.4549E-01 | -7.5801E-01 | 3.8738E-01 | -8.2189E-02 |
| 8 | -35.9549 | -2.0489E-02 | 6.1443E-02 | 1.6632E-02 | -7.0741E-02 | 1.6168E-01 | -1.9045E-01 | 1.0567E-01 | -1.9547E-02 | -1.3092E-03 |
| 9 | -1.2942 | -4.4928E-02 | 8.5623E-02 | -8.9719E-02 | 2.2625E-01 | -4.4363E-01 | 5.7994E-01 | -4.7293E-01 | 2.1186E-01 | -3.833E-02 |
| 10 | 99 | -1.0628E-01 | -6.3736E-02 | 4.058E-01 | -1.5333E+00 | 3.3751E+00 | -4.6021E+00 | 3.798E+00 | -1.7453E+00 | 3.4208E-01 |
| 11 | 23.2098 | -9.8761E-02 | 7.4559E-03 | 6.676E-02 | -2.8147E-01 | 5.459E-01 | -6.2045E-01 | 4.1798E-01 | -1.5577E-01 | 2.4902E-02 |
| 12 | -59.5272 | -1.0435E-01 | -3.0981E-02 | 1.2684E-02 | 2.3889E-02 | -5.2632E-02 | 4.803E-02 | -2.2124E-02 | 5.0721E-03 | -4.6005E-04 |
| 13 | -54.5328 | -9.1477E-02 | 4.2584E-02 | -5.5983E-02 | 4.4019E-02 | -2.1517E-02 | 4.4648E-03 | -1.462E-04 | 1.8507E-04 | -1.905E-05 |
| 14 | 2.4163 | -2.0548E-01 | 1.9648E-01 | -1.5787E-01 | 1.0588E-01 | -5.0183E-02 | 1.5648E-02 | -3.0331E-03 | 3.3065E-04 | -1.5485E-05 |
| 15 | -99 | -2.0715E-01 | 1.776E-01 | -1.3595E-01 | 8.5427E-02 | -3.8632E-02 | 1.1518E-02 | -2.1351E-03 | 2.2307E-04 | -1.001E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.137 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Four terms are printed without their minus signs: A14 of S9 (4.6021E+00), A8 and A12 of S12
  (5.5983E-02, 2.1517E-02) and A20 of S11 (4.6005E-04). With the signs the terms alternate as in the
  other examples, and the ray error at half the field falls from 930 to 30 µm. At the edge of the
  field about 0.1 mm remains.
- The patent prints the indices with two decimals only. That makes the calculated focal length 1.8 %
  short (6.130 instead of 6.24 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 6.227 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 6.13 mm and the patent prints 6.24. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
