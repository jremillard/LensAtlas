# Miniature camera lens, 6 elements, 4.32 mm, f/2.18

- lens: US9019626B2/example-2
- source: US9019626B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 2.18
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.32 mm at f/2.18, with a half field
of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.18 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.567 | 0.558 | 1.557 / 54.5 | element 1, asphere |
| 3 | 6.053 | 0.05 | air | asphere |
| 4 | 15.659 | 0.24 | 1.650 / 21.4 | element 2, asphere |
| 5 | 5.286 | 0.504 | air | asphere |
| 6 | 19.306 | 0.243 | 1.544 / 55.9 | element 3, asphere |
| 7 | -169.712 | 0.31 | air | asphere |
| 8 | -1.497 | 0.614 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.006 | 0.05 | air | asphere |
| 10 | -6.323 | 0.32 | 1.650 / 21.4 | element 5, asphere |
| 11 | -199.708 | 0.05 | air | asphere |
| 12 | 3.210 | 0.587 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.500 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.816 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.98628 | -4.1069E-02 | 4.6882E-02 | -2.1642E-01 | 2.6198E-01 | -1.6567E-01 | -5.907E-03 | 0 |
| 3 | -19.849 | -1.4027E-01 | 3.8793E-02 | 2.1748E-01 | -4.5056E-01 | 3.2434E-01 | -8.5958E-02 | 0 |
| 4 | -1 | -1.5767E-01 | 1.8204E-01 | 2.0587E-01 | -6.5533E-01 | 6.5107E-01 | -2.0723E-01 | 0 |
| 5 | 2.7038 | -2.8801E-02 | 1.2279E-01 | 2.0905E-01 | -6.7832E-01 | 7.6234E-01 | -2.5157E-01 | 0 |
| 6 | -18.438 | -1.3527E-01 | -3.1149E-01 | 9.2547E-01 | -2.0184E+00 | 2.0323E+00 | -7.0665E-01 | 1.5028E-02 |
| 7 | 1 | -8.4441E-02 | -2.138E-01 | 5.8078E-01 | -1.031E+00 | 9.3262E-01 | -3.4961E-01 | 3.9846E-02 |
| 8 | -4.9382 | -1.5243E-01 | 2.0345E-01 | -8.0682E-02 | 1.8006E-02 | -7.5382E-03 | 2.8016E-04 | 0 |
| 9 | -1.3152 | -3.2689E-02 | 1.9516E-01 | -3.8299E-01 | 4.4027E-01 | -2.516E-01 | 6.8177E-02 | -7.084E-03 |
| 10 | -0.99883 | -4.6294E-03 | -5.6021E-02 | 1.9968E-02 | -1.9917E-03 | 9.0698E-05 | -2.6043E-09 | 0 |
| 11 | -15.351 | -5.2178E-02 | -4.0444E-02 | 2.7401E-02 | -8.6445E-03 | 2.4376E-03 | -4.5336E-04 | 3.3209E-05 |
| 12 | -89.987 | -7.1443E-02 | -3.1052E-02 | 3.0432E-02 | -8.3744E-03 | 1.04E-03 | -5.2418E-05 | 3.199E-07 |
| 13 | -10.477 | -6.0206E-02 | 1.4028E-02 | -1.6668E-03 | -3.0296E-04 | 1.332E-04 | -1.7383E-05 | 8.0729E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
