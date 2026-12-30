# Miniature camera lens, 6 elements, 4.76 mm, f/1.6

- lens: US11307386B2/example-10
- source: US11307386B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.6
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.76 mm at f/1.6, with a half field of 39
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
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2611 | air | stop |
| 2 | 2.4000 | 0.516 | 1.544 / 55.86 | element 1, asphere |
| 3 | 20.9819 | 0.1653 | air | asphere |
| 4 | 10.0000 | 0.5684 | 1.535 / 55.66 | element 2, asphere |
| 5 | -45.9191 | 0.03 | air | asphere |
| 6 | 15.5211 | 0.25 | 1.671 / 19.48 | element 3, asphere |
| 7 | 3.8649 | 0.3241 | air | asphere |
| 8 | 3.8762 | 0.3024 | 1.671 / 19.48 | element 4, asphere |
| 9 | 4.7281 | 0.5248 | air | asphere |
| 10 | -5.8900 | 0.4027 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.2765 | 0.1964 | air | asphere |
| 12 | infinity | 0.4407 | 1.661 / 20.37 | filter or cover glass, asphere |
| 13 | infinity | 0.237 | air | asphere |
| 14 | 7.0902 | 0.48 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.6087 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5587 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -1.578042 | -5.04888E-03 | -4.95792E-02 | 1.2044E-01 | -2.359106E-01 | 2.749849E-01 | -1.983443E-01 | 8.78535E-02 | -2.164841E-02 | 2.249496E-03 |
| 3 | -19.68015 | -4.851684E-02 | -2.178744E-02 | 1.213445E-01 | -2.416859E-01 | 3.02403E-01 | -2.357433E-01 | 1.114619E-01 | -2.897194E-02 | 3.151803E-03 |
| 4 | 2.827835 | -4.497292E-02 | 6.220331E-02 | -5.470239E-02 | 7.706774E-02 | -5.987169E-02 | 1.569438E-02 | 5.382041E-03 | -4.128048E-03 | 6.930637E-04 |
| 5 | 0 | -1.110752E-01 | 3.464784E-01 | -8.951157E-01 | 1.370799E+00 | -1.32469E+00 | 8.190226E-01 | -3.128946E-01 | 6.698071E-02 | -6.126349E-03 |
| 6 | 0 | -7.341816E-02 | 3.670389E-01 | -1.010824E+00 | 1.637073E+00 | -1.713845E+00 | 1.187773E+00 | -5.207202E-01 | 1.297957E-01 | -1.395882E-02 |
| 7 | 2.280547 | -1.052718E-02 | 3.765614E-02 | 1.329634E-01 | -7.108769E-01 | 1.447525E+00 | -1.609771E+00 | 1.033108E+00 | -3.582093E-01 | 5.206324E-02 |
| 8 | -4.684959 | -8.411389E-02 | -6.588636E-03 | 7.047183E-02 | -1.421988E-01 | 1.37005E-01 | -7.078239E-02 | 1.550075E-02 | 0 | 0 |
| 9 | -0.2530434 | -7.882449E-02 | 2.985282E-03 | -8.684272E-03 | 1.181031E-03 | 4.368255E-03 | -5.50609E-03 | 2.033324E-03 | 0 | 0 |
| 10 | -0.4006618 | 3.913418E-02 | -3.598701E-02 | -1.910302E-03 | 1.561088E-02 | -1.027008E-02 | 1.980846E-03 | 0 | 0 | 0 |
| 11 | -5.405155 | 1.092597E-01 | -2.192776E-01 | 1.831254E-01 | -8.347364E-02 | 2.263454E-02 | -3.564884E-03 | 2.532212E-04 | 0 | 0 |
| 12 | 0 | 1.920929E-01 | -3.216343E-01 | 2.187639E-01 | -9.116332E-02 | 2.217519E-02 | -2.793763E-03 | 1.398958E-04 | 0 | 0 |
| 13 | 0 | 1.269719E-01 | -1.941981E-01 | 1.109825E-01 | -3.711419E-02 | 7.253192E-03 | -7.507837E-04 | 3.165895E-05 | 0 | 0 |
| 14 | 4.224556 | -2.600616E-01 | 1.221803E-01 | -3.143571E-02 | 5.036676E-03 | -5.009306E-04 | 2.83372E-05 | -6.988483E-07 | 0 | 0 |
| 15 | -8.836801 | -1.24591E-01 | 6.024715E-02 | -1.714897E-02 | 2.981166E-03 | -3.145799E-04 | 1.829812E-05 | -4.436602E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
