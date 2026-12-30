# Miniature camera lens, 5 elements, 3.93 mm, f/1.8

- lens: US11131835B2/example-2
- source: US11131835B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.93 mm at f/1.8, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4756 | air | stop |
| 2 | 1.3660 | 0.647 | 1.544 / 55.86 | element 1, asphere |
| 3 | 4.9230 | 0.1222 | air | asphere |
| 4 | 15.3559 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 3.7822 | 0.296 | air | asphere |
| 6 | 9.7439 | 0.31 | 1.661 / 20.37 | element 3, asphere |
| 7 | 15.1618 | 0.5666 | air | asphere |
| 8 | -7.2545 | 0.6402 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1599 | 0.1821 | air | asphere |
| 10 | -4.8816 | 0.471 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.4023 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.6056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.4726951 | -2.482468E-03 | 1.568026E-01 | -4.540849E-01 | 8.53695E-01 | -9.527863E-01 | 5.879519E-01 | -1.595E-01 | 0 | 0 |
| 3 | 0 | -1.254394E-01 | 2.417127E-01 | -4.426186E-01 | 6.266254E-01 | -5.548048E-01 | 2.463519E-01 | -4.54397E-02 | 0 | 0 |
| 4 | 10.00008 | -2.444044E-01 | 8.326968E-01 | -1.583368E+00 | 2.322305E+00 | -2.178206E+00 | 1.12968E+00 | -2.330586E-01 | 0 | 0 |
| 5 | -8.332713 | -9.79951E-02 | 2.944891E-01 | 8.110366E-01 | -3.953553E+00 | 7.887309E+00 | -7.762167E+00 | 3.210163E+00 | 0 | 0 |
| 6 | 0 | -1.540347E-01 | -6.526134E-01 | 3.756337E+00 | -1.094578E+01 | 1.298693E+01 | 8.800188E+00 | -4.38772E+01 | 4.721995E+01 | -1.75E+01 |
| 7 | 0 | -1.487336E-01 | -3.990952E-02 | 4.335981E-01 | -2.027196E+00 | 5.000961E+00 | -7.044935E+00 | 5.698956E+00 | -2.432795E+00 | 4.214481E-01 |
| 8 | 0 | 8.156777E-03 | -1.224879E-01 | 1.44522E-01 | -1.292895E-01 | 5.75074E-02 | -5.498373E-03 | -2.478901E-03 | 3.777081E-04 | 2.95302E-05 |
| 9 | -3.698988 | -3.934181E-03 | -1.247836E-01 | 1.948506E-01 | -1.821976E-01 | 1.194737E-01 | -4.988675E-02 | 1.211943E-02 | -1.534305E-03 | 7.674029E-05 |
| 10 | -0.8514554 | -1.394455E-01 | 2.372341E-02 | 5.992698E-02 | -4.147759E-02 | 1.182572E-02 | -1.419348E-03 | -2.583688E-05 | 2.262848E-05 | -1.56329E-06 |
| 11 | -9.125963 | -1.163086E-01 | 6.679563E-02 | -2.960548E-02 | 9.252368E-03 | -1.999238E-03 | 2.832885E-04 | -2.50656E-05 | 1.34096E-06 | -3.733894E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
