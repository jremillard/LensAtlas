# Miniature camera lens, 4 elements, 1.23 mm, f/1.63

- lens: US12135467B2/table-8
- source: US12135467B2
- example: Table 7, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.23
- f_number: 1.63
- half_field_deg: 38.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.23 mm at f/1.63, with a
half field of 38.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.819 from surface 1.
- Stop: 0.01 in front of surface 1.
- F-number 1.63 (focal length divided by entrance pupil diameter).
- Half field: 38.12 degrees.
- Image: surface 11, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2216 | 0.4503 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.0589 | 0.0681 | air | asphere |
| 3 | 1.2732 | 0.3 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.1991 | 0.1308 | air | asphere |
| 5 | 30.0000 | 1.0522 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.4369 | 0.02 | air | asphere |
| 7 | -50.0000 | 0.4588 | 1.55 / 56.1 | element 4, asphere |
| 8 | 0.3903 | 0.473 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.424027 | air |  |
| 11 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.1908 | -4.2396E-02 | 2.3251E+00 | -7.4862E+01 | 1.0858E+03 | -8.5579E+03 | 2.7923E+04 | 4.8002E+04 | -6.0509E+05 | 1.2211E+06 |
| 2 | -90 | -2.768E+00 | 1.0695E+01 | -3.4482E+01 | -3.8677E+02 | 7.3576E+03 | -5.6272E+04 | 2.3235E+05 | -5.0835E+05 | 4.6232E+05 |
| 3 | -19.1863 | -1.77E+00 | 6.7473E-01 | -3.6603E+01 | 5.1004E+02 | -3.6698E+03 | 1.6307E+04 | -4.3546E+04 | 5.9893E+04 | -2.7477E+04 |
| 4 | -4.0077 | -1.4664E-01 | -5.8306E+00 | 4.2487E+01 | -2.3304E+02 | 1.0553E+03 | -3.6059E+03 | 8.1032E+03 | -1.038E+04 | 5.7102E+03 |
| 5 | 90 | 5.0684E-01 | -1.3504E+00 | 1.4834E-01 | 1.0339E+01 | -4.5346E+01 | 1.0081E+02 | -1.659E+02 | 2.1238E+02 | -1.377E+02 |
| 6 | -3.7303 | -1.1847E+00 | 8.6887E+00 | -5.4293E+01 | 2.3759E+02 | -6.8483E+02 | 1.2745E+03 | -1.4671E+03 | 9.4677E+02 | -2.6118E+02 |
| 7 | -90 | -1.6775E-01 | -3.7565E-01 | -5.6867E+00 | 4.5104E+01 | -1.5379E+02 | 2.9337E+02 | -3.2326E+02 | 1.9199E+02 | -4.7506E+01 |
| 8 | -4.0025 | -4.0698E-01 | 6.3823E-01 | -8.9614E-01 | 9.377E-01 | -7.1187E-01 | 3.8208E-01 | -1.3815E-01 | 3.0042E-02 | -2.9293E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.23 | mm | 0.0107 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.4768 for the last distance. There the rays do not meet: they come together
  0.424 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 1.235 mm and the rays meet; with the printed ones it is
  1.225 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The patent counts the object distance 2.809 from the stop, which is 0.01 in front of surface 1.
