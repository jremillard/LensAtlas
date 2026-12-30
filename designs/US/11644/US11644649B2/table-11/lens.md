# Miniature camera lens, 6 elements, 6.01 mm

- lens: US11644649B2/table-11
- source: US11644649B2
- example: Table 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.01 mm.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6684 | 0.8226 | 1.55 / 56.1 | element 1, asphere |
| 2 | 46.6829 | 0.03 | air | asphere |
| 3 | 6.3639 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1238 | 0.2843 | air | asphere |
| 5 | infinity | 0.0353 | air | stop |
| 6 | 2.4880 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 7 | 2.3189 | 0.3879 | air | asphere |
| 8 | 18.9952 | 0.3351 | 1.65 / 23.5 | element 4, asphere |
| 9 | -8.1678 | 0.8652 | air | asphere |
| 10 | -3.0219 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 11 | -6.8065 | 1.0093 | air | asphere |
| 12 | -3.4201 | 0.1352 | 1.55 / 56.1 | element 6, asphere |
| 13 | -18.1015 | 0.6322 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.1229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0128 | -4.2771E-03 | 6.7005E-04 | -1.7972E-03 | -4.9676E-04 | 1.0327E-03 | -5.0537E-04 | 1.0112E-04 |
| 2 | 28.2052 | -4.4532E-02 | 8.8372E-02 | -5.3183E-02 | 2.6292E-02 | -2.4014E-02 | 1.4341E-02 | -3.0225E-03 |
| 3 | -0.8906 | -6.4023E-02 | 5.2474E-02 | 9.8176E-02 | -1.2527E-01 | 2.874E-02 | 1.3952E-02 | -5.1128E-03 |
| 4 | -0.4055 | -1.0893E-02 | -2.7712E-02 | 2.395E-01 | -1.6416E-01 | 8.2946E-02 | -1.0746E-01 | 4.8676E-02 |
| 6 | -0.8131 | -4.795E-02 | -4.7074E-02 | 3.6933E-01 | -1.6422E-01 | 2.7706E-02 | -7.4303E-02 | 5.0518E-02 |
| 7 | 0.0436 | -7.1681E-02 | -8.1709E-02 | 5.5915E-01 | -7.4262E-01 | 9.4013E-01 | -6.7673E-01 | 2.0485E-01 |
| 8 | -120 | -2.2289E-02 | -3.3219E-02 | -3.6214E-02 | 2.6429E-01 | -3.5151E-01 | 2.4553E-01 | -7.5746E-02 |
| 9 | 4.0811 | -1.5406E-02 | -4.6694E-02 | 9.4698E-03 | 6.2252E-02 | -7.5044E-02 | 4.4565E-02 | -1.1055E-02 |
| 10 | 3.1885 | -8.6695E-03 | -2.3749E-01 | 7.8421E-02 | 1.838E-01 | -3.1919E-01 | 2.0201E-01 | -4.419E-02 |
| 11 | 18.931 | 5.9361E-02 | -2.5641E-01 | 2.6237E-01 | -1.6157E-01 | 6.7066E-02 | -1.5827E-02 | 1.5377E-03 |
| 12 | -6.3532 | 2.6913E-02 | -6.1903E-02 | 2.6288E-02 | 5.5704E-04 | -2.4874E-03 | 5.5136E-04 | -3.9537E-05 |
| 13 | 64.052 | -1.5519E-02 | -3.2981E-02 | 1.5624E-02 | -1.5069E-03 | -2.2411E-04 | 4.1485E-05 | -1.5937E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.124 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.62 | mm | 0.0262 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 6.004 mm and the rays meet; with
  the printed ones it is 5.896 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
