# Miniature camera lens, 5 elements, 3.78 mm, f/1.83

- lens: US12601897B2/table-1
- source: US12601897B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 1.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.78 mm at f/1.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3548 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5618 | 0.6421 | 1.55 / 56.1 | element 1, asphere |
| 2 | 7.2943 | 0.0592 | air | asphere |
| 3 | 4.6811 | 0.254 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.5512 | 0.2486 | air | asphere |
| 5 | 7.1895 | 0.4482 | 1.55 / 56.1 | element 3, asphere |
| 6 | -8.8436 | 0.5209 | air | asphere |
| 7 | -5.2357 | 0.8266 | 1.67 / 20.4 | element 4, asphere |
| 8 | -5.5875 | 0.0598 | air | asphere |
| 9 | 2.6850 | 0.675 | 1.54 / 55.9 | element 5, asphere |
| 10 | 1.2822 | 0.3748 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.294 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3874 | 3.0886E-03 | -3.2859E-03 | -1.364E-03 | -2.8364E-04 | -1.0861E-04 | -4.7285E-06 | -2.1176E-05 | 1.2084E-07 | -1.0423E-05 |
| 2 | 38.1635 | -8.6043E-02 | 2.4348E-03 | -4.7951E-03 | -2.7836E-04 | -4.5626E-04 | -1.455E-04 | -5.8825E-05 | -1.6703E-05 | 5.8773E-06 |
| 3 | -19.8493 | -3.5597E-02 | 1.6848E-02 | -5.0426E-03 | -7.7764E-04 | -1.0068E-03 | -4.4227E-04 | -1.8328E-04 | -5.9111E-05 | -7.146E-06 |
| 4 | 1.9431 | -2.2021E-02 | 1.2977E-02 | 1.2002E-03 | 8.2815E-04 | 1.5226E-04 | -8.963E-06 | -3.3809E-05 | -3.1739E-05 | -1.1254E-05 |
| 5 | 49.487 | -1.0264E-01 | 4.8769E-04 | 4.1815E-03 | 2.1028E-03 | 5.4344E-04 | 4.1051E-05 | -1.1415E-04 | -6.889E-05 | -4.0711E-05 |
| 6 | -96.7211 | -1.2998E-01 | -5.652E-03 | 4.1977E-03 | 1.7941E-03 | 8.787E-04 | 3.3539E-04 | 1.7081E-04 | 5.3812E-05 | 3.2668E-05 |
| 7 | 17.9717 | -1.116E-01 | -4.6644E-02 | -5.3834E-03 | -2.0646E-03 | -5.1351E-04 | -4.0547E-04 | -1.4991E-04 | -1.2518E-04 | -2.6182E-05 |
| 8 | 8.6317 | -9.4714E-02 | -1.0467E-02 | 4.0816E-03 | 1.3085E-02 | -4.2482E-03 | 1.9968E-03 | -3.4085E-04 | -4.8897E-05 | 1.5076E-04 |
| 9 | -15.593 | -1.1356E+00 | 3.6295E-01 | -5.561E-02 | 2.992E-02 | -2.4731E-02 | 7.81E-03 | -1.7662E-03 | 4.1692E-03 | 1.3557E-03 |
| 10 | -5.4976 | -1.5139E+00 | 9.6701E-02 | -6.062E-02 | 4.0822E-02 | 9.0176E-03 | 1.6595E-02 | 4.4027E-03 | 2.2218E-03 | 2.2552E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4 the focal length is 3.781 mm and the rays meet; with
  the printed ones it is 3.73 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
