# Miniature camera lens, 7 elements, 6.227 mm, f/1.8

- lens: US11754810B2/embodiment-1
- source: US11754810B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.227
- f_number: 1.8
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.227 mm at f/1.8, with a half field
of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.78 | air | stop in the patent, stop |
| 2 | 2.26 | 0.902 | 1.5267 / 76.61 | 1 in the patent, element 1, asphere |
| 3 | 6.322 | 0.331 | air | 2 in the patent, asphere |
| 4 | 9.188 | 0.366 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.973 | 0.247 | air | 4 in the patent, asphere |
| 6 | 12.036 | 0.383 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 27.992 | 0.241 | air | 6 in the patent, asphere |
| 8 | 101.541 | 0.375 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 16.111 | 0.465 | air | 8 in the patent, asphere |
| 10 | 24.425 | 0.496 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 66.484 | 0.445 | air | 10 in the patent, asphere |
| 12 | 2.889 | 0.58 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 7.879 | 0.799 | air | 12 in the patent, asphere |
| 14 | -3.771 | 0.5 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 7.084 | 0.188 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.556 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.22519 | 2.23E-03 | 2.075E-03 | -3.1607E-03 | 4.3908E-03 | -3.7673E-03 | 2.0495E-03 | -6.8751E-04 |
| 3 | -27.365 | 9.4424E-03 | -3.7548E-03 | 3.4235E-04 | 6.1515E-04 | -4.0698E-04 | -7.906E-06 | 8.831E-05 |
| 4 | 26.066 | -1.8793E-02 | 5.1095E-03 | -5.4961E-03 | 9.4254E-03 | -8.5211E-03 | 4.6759E-03 | -1.5176E-03 |
| 5 | -26.207 | 5.0186E-03 | -2.0971E-04 | 2.486E-03 | -3.2386E-03 | 8.2772E-03 | -9.2913E-03 | 5.6774E-03 |
| 6 | -99.9 | -3.2057E-03 | -6.8072E-03 | -3.0679E-03 | 2.6908E-03 | -1.1292E-03 | -3.9033E-04 | 6.7965E-04 |
| 7 | -54.432 | -1.5732E-02 | -1.2816E-03 | 5.7804E-03 | -2.3507E-02 | 2.9337E-02 | -2.0634E-02 | 8.3132E-03 |
| 8 | 99.9 | -5.5523E-02 | 1.5614E-02 | -1.8516E-02 | 2.0771E-02 | -2.0774E-02 | 1.4516E-02 | -6.622E-03 |
| 9 | -99.99 | -4.7997E-02 | 1.4213E-02 | -9.4606E-03 | 3.9069E-03 | -2.5812E-04 | -7.2876E-04 | 4.3386E-04 |
| 10 | 14.71 | -4.4024E-02 | 2.1976E-02 | -1.7359E-02 | 8.0828E-03 | -2.3367E-03 | 1.4056E-04 | 1.3114E-04 |
| 11 | 99.9 | -7.9753E-02 | 4.0326E-02 | -2.3476E-02 | 1.1341E-02 | -4.0846E-03 | 9.7829E-04 | -1.4079E-04 |
| 12 | -6.9434 | -1.4162E-02 | -3.5243E-03 | -1.0664E-03 | 6.3098E-04 | -1.1296E-04 | 1.0876E-05 | -6.1659E-07 |
| 13 | 2.7061 | 1.211E-02 | -1.3817E-02 | 2.9597E-03 | -2.6928E-04 | -1.9292E-06 | 3.021E-06 | -3.0915E-07 |
| 14 | -0.586 | -3.9527E-02 | 1.8679E-02 | -3.9709E-03 | 5.5007E-04 | -5.1487E-05 | 3.1894E-06 | -1.2442E-07 |
| 15 | -60.006 | -3.1252E-02 | 9.0883E-03 | -1.7475E-03 | 2.1966E-04 | -1.8623E-05 | 1.0524E-06 | -3.747E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2981E-04 | -1.0746E-05 |
| 3 | -3.1621E-05 | 3.4032E-06 |
| 4 | 2.6775E-04 | -1.9844E-05 |
| 5 | -1.8073E-03 | 2.4325E-04 |
| 6 | -2.6328E-04 | 3.6206E-05 |
| 7 | -1.7224E-03 | 1.3523E-04 |
| 8 | 1.7948E-03 | -2.1638E-04 |
| 9 | -1.0328E-04 | 9.1213E-06 |
| 10 | -3.8438E-05 | 3.3746E-06 |
| 11 | 1.0901E-05 | -3.4915E-07 |
| 12 | 1.9563E-08 | -2.6949E-10 |
| 13 | 1.3848E-08 | -2.3937E-10 |
| 14 | 2.7572E-09 | -2.6393E-11 |
| 15 | 7.5057E-10 | -6.3837E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.227 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.6 deg | 5.644 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.91367): chief ray traces to 5.21 at 39 degrees but above
  about 40 degrees fails at parsed surface 11 with the printed coefficients (which agree with the
  inflexion-point table).
