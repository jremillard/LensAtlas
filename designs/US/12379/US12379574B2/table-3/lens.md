# Miniature camera lens, 6 elements, 3.34 mm

- lens: US12379574B2/table-3
- source: US12379574B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.34
- f_number: 1.91
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.34 mm, with a half
field of 41.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2893 | air | 0 in the patent, stop |
| 2 | 1.3494 | 0.6419 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -99.9831 | 0.0609 | air | 2 in the patent, asphere |
| 4 | -6.8622 | 0.2 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 6.9836 | 0.2409 | air | 4 in the patent, asphere |
| 6 | 7.9951 | 0.2619 | 1.62 / 25.8 | 5 in the patent, element 3, asphere |
| 7 | 9.0558 | 0.1937 | air | 6 in the patent, asphere |
| 8 | 16.2161 | 0.2033 | 1.68 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 6.0277 | 0.2586 | air | 8 in the patent, asphere |
| 10 | 2.5573 | 0.4756 | 1.54 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | -4.4336 | 0.4024 | air | 10 in the patent, asphere |
| 12 | -4.1031 | 0.33 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.7829 | 0.1025 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.479 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1562 | -4.0774E-02 | -1.0166E-02 | -2.725E-03 | -4.1856E-04 | -5.3793E-05 | 4.733E-05 | 5.5138E-06 |
| 3 | -98.9519 | -3.2107E-02 | -3.1921E-03 | -5.3193E-04 | 3.4538E-04 | 3.9712E-05 | -3.3786E-05 | -2.4431E-05 |
| 4 | -99 | 4.1432E-02 | 7.1278E-03 | 6.2904E-04 | 6.978E-04 | 8.1901E-07 | 1.5243E-05 | -1.5509E-05 |
| 5 | -83.904 | 3.4067E-02 | 2.3265E-03 | 1.752E-04 | 1.6558E-04 | 6.6441E-05 | -1.4749E-07 | 1.9119E-05 |
| 6 | 2.5889 | -9.249E-02 | -2.0789E-03 | 3.652E-04 | 4.6589E-04 | 1.3205E-04 | 5.8575E-05 | 8.1639E-06 |
| 7 | 17.6741 | -1.4258E-01 | 4.7428E-03 | 2.4954E-03 | 1.6309E-03 | 1.6368E-04 | 1.6115E-04 | -6.0616E-06 |
| 8 | -61.5361 | -2.9404E-01 | 3.9262E-02 | -1.3225E-02 | 1.3857E-03 | 1.546E-03 | 2.1024E-03 | 2.8915E-04 |
| 9 | -19.6515 | -3.8395E-01 | 1.0896E-01 | -3.8261E-02 | 1.7678E-03 | 1.7367E-03 | 9.446E-04 | -1.1625E-03 |
| 10 | -20.056 | -7.0308E-01 | 1.0215E-01 | 8.3426E-02 | -6.7108E-03 | -1.6897E-02 | -2.9131E-03 | 3.0365E-03 |
| 11 | 0 | -7.0402E-02 | -8.4221E-02 | 2.5029E-02 | 4.8929E-03 | 4.5097E-03 | 4.7099E-03 | 3.2015E-04 |
| 12 | -1.8569 | -2.5612E-01 | 3.3314E-01 | -1.7016E-01 | 8.1347E-02 | -3.4756E-02 | 1.1302E-02 | -4.24E-03 |
| 13 | -17.2035 | -1.2719E+00 | 2.3411E-01 | -4.8701E-02 | 4.5734E-02 | -1.9475E-02 | 5.4709E-03 | -3.3089E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.5182E-05 | 2.7647E-06 |
| 3 | -1.8777E-05 | 1.1693E-05 |
| 4 | -1.1703E-05 | -9.1052E-06 |
| 5 | -1.6489E-05 | 6.1903E-06 |
| 6 | 2.1329E-06 | -4.3283E-07 |
| 7 | 2.3445E-05 | -5.2195E-06 |
| 8 | -4.0239E-05 | -6.5015E-05 |
| 9 | -2.0122E-04 | 5.0495E-05 |
| 10 | 2.3397E-03 | 1.0361E-03 |
| 11 | -8.6271E-04 | -1.9294E-04 |
| 12 | 1.6786E-03 | -5.0006E-04 |
| 13 | 1.2664E-03 | -5.3288E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** with the printed aspheric terms real rays do not meet. The terms fall off so
  slowly with the power that they seem to be meant for a height divided by a normalization radius,
  but the patent tells none. The first-order values are not affected.
