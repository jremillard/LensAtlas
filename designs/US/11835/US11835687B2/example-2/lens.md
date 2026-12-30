# Miniature camera lens, 6 elements, 4.22 mm, f/1.8

- lens: US11835687B2/example-2
- source: US11835687B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/1.8, with a half field of 39.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.331969 | air | stop |
| 2 | 2.1365558309 | 0.581741 | 1.544503 / 55.98 | element 1, asphere |
| 3 | 8.8824019945 | 0.286499 | air | asphere |
| 4 | 4.5771666336 | 0.24 | 1.661172 / 20.37 | element 2, asphere |
| 5 | 2.3885912257 | 0.299626 | air | asphere |
| 6 | 6.8385427586 | 0.755493 | 1.544503 / 55.98 | element 3, asphere |
| 7 | -4.1117979138 | 0.355705 | air | asphere |
| 8 | -1.4268625080 | 0.39 | 1.614220 / 25.58 | element 4, asphere |
| 9 | -1.5752590900 | 0.1 | air | asphere |
| 10 | 2.5731066101 | 0.44 | 1.544503 / 55.98 | element 5, asphere |
| 11 | 2.9792059816 | 0.505134 | air | asphere |
| 12 | 2.0611453536 | 0.39 | 1.534809 / 55.66 | element 6, asphere |
| 13 | 1.1672627531 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.563000 / 51.30 | filter or cover glass |
| 15 | infinity | 0.701174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.811608E-03 | 2.641164E-02 | -5.609365E-02 | 8.22553E-02 | -7.438117E-02 | 3.79666E-02 | -8.758928E-03 |
| 3 | 32.03077 | -3.902261E-02 | 1.206869E-03 | 5.940339E-02 | -1.079781E-01 | 8.741578E-02 | -3.798058E-02 | 6.16508E-03 |
| 4 | -4.554671 | -2.198479E-01 | 2.221479E-01 | -2.425703E-01 | 2.674098E-01 | -2.293582E-01 | 1.061076E-01 | -1.939547E-02 |
| 5 | -2.769677 | -1.927045E-01 | 1.888566E-01 | -1.274024E-01 | 6.190493E-02 | -2.513533E-02 | 2.903558E-03 | 1.505806E-03 |
| 6 | 0.3518633 | -5.089726E-02 | 1.269782E-02 | 4.349564E-03 | -9.468597E-02 | 1.457334E-01 | -9.463364E-02 | 2.218201E-02 |
| 7 | 4.300062 | -6.489278E-02 | 1.673093E-01 | -2.65715E-01 | 1.983832E-01 | -6.588769E-02 | 4.547849E-03 | 1.362724E-03 |
| 8 | -1.189859 | -3.567133E-02 | 4.025111E-01 | -6.890226E-01 | 6.127316E-01 | -2.92775E-01 | 7.187921E-02 | -7.18843E-03 |
| 9 | -0.5455782 | 2.83215E-02 | 1.25039E-01 | -1.923568E-01 | 1.482845E-01 | -5.702743E-02 | 1.076097E-02 | -8.03623E-04 |
| 10 | -1.280944 | 6.567094E-02 | -1.40604E-01 | 8.264989E-02 | -3.233095E-02 | 8.447423E-03 | -1.408899E-03 | 1.100904E-04 |
| 11 | 0.3633943 | 6.401652E-02 | -1.068832E-01 | 4.673261E-02 | -1.119327E-02 | 1.099371E-03 | 3.671339E-05 | -1.00326E-05 |
| 12 | -10.68293 | -2.20934E-01 | 1.317172E-01 | -6.274697E-02 | 1.860274E-02 | -3.039324E-03 | 2.535446E-04 | -8.482499E-06 |
| 13 | -5.40534 | -1.382742E-01 | 7.484503E-02 | -3.063371E-02 | 7.817975E-03 | -1.139252E-03 | 8.625781E-05 | -2.624275E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Field: the patent also prints the image height 3.53 mm.
