# Miniature camera lens, 6 elements, 3.56 mm, f/2.35

- lens: US8780457B2/example-5
- source: US8780457B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.35
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.56 mm at f/2.35, with a
half field of 38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.35 (focal length divided by entrance pupil diameter).
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.585 | 0.426 | 1.535 / 55.7 | element 1, asphere |
| 2 | 10.064 | 0.054 | air | asphere |
| 3 | infinity | 0.261 | air | stop |
| 4 | -2.910 | 0.22 | 1.650 / 21.4 | element 2, asphere |
| 5 | -35.714 | 0.116 | air | asphere |
| 6 | 4.703 | 0.438 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.390 | 0.17 | air | asphere |
| 8 | -2.420 | 0.25 | 1.583 / 30.2 | element 4, asphere |
| 9 | -3.287 | 0.257 | air | asphere |
| 10 | -1.913 | 0.58 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.984 | 0.27 | air | asphere |
| 12 | 3.709 | 0.466 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.920 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.054131 | 1.2595E-02 | 4.0438E-02 | 6.7684E-02 | -4.7221E-01 | 9.3712E-01 | -6.4752E-01 | 0 |
| 2 | 28.065 | 1.876E-02 | 3.297E-02 | -2.6971E-01 | 6.7333E-01 | -8.8682E-01 | 2.6609E-01 | 0 |
| 4 | -5.0966 | 2.1939E-02 | 1.8796E-01 | -1.0531E+00 | 2.1544E+00 | -2.6884E+00 | 1.2648E+00 | 0 |
| 5 | -90 | -7.2363E-02 | 4.1831E-01 | -1.1158E+00 | 1.7703E+00 | -1.7284E+00 | 7.3834E-01 | 0 |
| 6 | -5.2304 | -2.5714E-01 | 2.8465E-01 | -5.0141E-01 | 6.2309E-01 | -4.7903E-01 | 1.5915E-01 | 0 |
| 7 | 1 | -1.2494E-01 | -1.0601E-02 | 1.2253E-02 | -4.0456E-03 | 3.3522E-03 | 0 | 0 |
| 8 | 0.14838 | -2.2111E-02 | 1.536E-02 | -2.1172E-02 | -7.7224E-05 | -3.0239E-09 | 0 | 0 |
| 9 | 0.66757 | -5.5523E-03 | -1.5995E-02 | 8.71E-03 | 4.7037E-03 | -1.6699E-03 | 0 | 0 |
| 10 | -0.43146 | -2.0471E-02 | -1.3824E-01 | -1.0187E-02 | 2.6145E-01 | -1.7846E-01 | 3.5322E-02 | 0 |
| 11 | -1.0245 | 1.2358E-01 | -2.0637E-01 | 1.0851E-01 | 1.9382E-02 | -1.9091E-02 | 2.5135E-03 | 0 |
| 12 | -81.014 | -1.24E-01 | -1.0171E-01 | 2.0694E-01 | -1.417E-01 | 4.7814E-02 | -7.897E-03 | 5.1034E-04 |
| 13 | -4.4852 | -1.3494E-01 | 6.8124E-02 | -2.1981E-02 | 4.0875E-03 | -4.5986E-04 | 2.9808E-05 | -8.2094E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
