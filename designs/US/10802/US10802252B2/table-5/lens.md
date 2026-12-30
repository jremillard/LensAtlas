# Miniature camera lens, 6 elements, 3.653 mm, f/2.2

- lens: US10802252B2/table-5
- source: US10802252B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.653
- f_number: 2.2
- half_field_deg: 38.955
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.653 mm at f/2.2, with a half field of
38.955 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.08 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 38.955 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3938 | 0.407 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 10.9419 | 0.032 | air | asphere |
| 3 | 11.8467 | 0.222 | 1.5441 / 56.04 | element 2, asphere |
| 4 | 10.6498 | 0.068 | air | asphere |
| 5 | 16.9076 | 0.4 | 1.8929 / 20.36 | element 3, asphere |
| 6 | 4.7804 | 0.327 | air | asphere |
| 7 | 4.8488 | 0.231 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 3.8701 | 0.311 | air | asphere |
| 9 | 16.8177 | 0.749 | 1.5441 / 56.04 | element 5, asphere |
| 10 | -1.2030 | 0.32 | air | asphere |
| 11 | -1.0848 | 0.23 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 3.5271 | 0.147 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.17941 | -1.7362E-02 | -1.9833E-02 | -3.3166E-02 | -1.1474E-02 | -5.3392E-02 | -5.1256E-02 | 4.9245E-02 |
| 2 | 15.753 | -5.5931E-02 | 3.1532E-03 | -1.8682E-02 | -4.8946E-02 | -5.2864E-02 | 2.7992E-02 | 4.643E-02 |
| 3 | 70.952 | -2.4558E-02 | 5.4106E-03 | -1.6613E-02 | -4.227E-02 | -2.8031E-02 | 3.6467E-03 | -5.1654E-03 |
| 4 | -64.194 | -4.1256E-02 | -7.2225E-02 | -1.2815E-02 | -2.5897E-02 | -3.0563E-03 | 1.9422E-04 | -1.8888E-03 |
| 5 | -44.843 | -1.7842E-02 | 3.261E-02 | -1.7258E-02 | 4.057E-02 | 5.1575E-02 | -9.5389E-03 | -1.9668E-02 |
| 6 | 12.655 | 1.2956E-02 | 7.3403E-02 | 5.8581E-02 | -1.9019E-02 | -1.3471E-02 | 2.8774E-02 | 1.8716E-01 |
| 7 | -63.657 | -2.0427E-01 | 7.1581E-02 | -7.7776E-02 | -2.8087E-02 | 6.6006E-02 | 6.9383E-02 | -1.4333E-01 |
| 8 | -30.142 | -1.9478E-01 | 4.9098E-02 | -8.5166E-03 | -1.4778E-02 | 7.4766E-03 | 3.1561E-02 | -1.9372E-02 |
| 9 | 95.101 | -3.2039E-02 | -4.9009E-02 | 1.8292E-02 | -8.6606E-03 | -8.3218E-04 | 5.1393E-03 | -1.5471E-03 |
| 10 | -5.5421 | 2.1844E-03 | 1.6839E-02 | -1.6525E-02 | 3.2619E-03 | 6.7888E-04 | -5.1522E-04 | 7.9942E-05 |
| 11 | -6.1562 | -6.513E-02 | 1.0826E-02 | 4.975E-04 | -1.1962E-07 | 5.7469E-06 | 1.1178E-06 | -1.0703E-06 |
| 12 | -45.436 | -3.4555E-02 | 2.2092E-03 | -1.0234E-03 | 4.2888E-05 | -4.6959E-05 | 1.94E-05 | -1.6638E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.653 | mm | 0.0146 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.955 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
