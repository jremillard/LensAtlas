# Miniature camera lens, 6 elements, 5.57 mm, f/1.85

- lens: US10678021B2/example-4
- source: US10678021B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 1.85
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.57 mm at f/1.85, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6864 | air | stop |
| 2 | 1.8569 | 0.91 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.0049 | 0.0603 | air | asphere |
| 4 | 5.1448 | 0.272 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.4735 | 0.4625 | air | asphere |
| 6 | 8.3024 | 0.31 | 1.661 / 20.37 | element 3, asphere |
| 7 | 6.7689 | 0.2203 | air | asphere |
| 8 | -10.0238 | 0.6302 | 1.535 / 55.66 | element 4, asphere |
| 9 | -4.443 | 0.8128 | air | asphere |
| 10 | 4.8191 | 0.55 | 1.661 / 20.37 | element 5, asphere |
| 11 | 4.3335 | 0.1947 | air | asphere |
| 12 | 3.6522 | 0.501 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.9622 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.111594E-03 | 4.390541E-02 | -1.18054E-01 | 2.000953E-01 | -2.130619E-01 | 1.422831E-01 | -5.789803E-02 |
| 3 | 0 | -1.375849E-01 | 1.861026E-01 | -2.227964E-01 | 2.776258E-01 | -2.788869E-01 | 1.86863E-01 | -7.704877E-02 |
| 4 | 0 | -1.594074E-01 | 2.243824E-01 | -1.887395E-01 | 1.57848E-01 | -1.409545E-01 | 1.028481E-01 | -4.896303E-02 |
| 5 | 0 | -7.325244E-02 | 3.004185E-01 | -8.856036E-01 | 2.136778E+00 | -3.415915E+00 | 3.486739E+00 | -2.181214E+00 |
| 6 | 0 | -9.922091E-02 | 1.650987E-01 | -6.422379E-01 | 1.595913E+00 | -2.533675E+00 | 2.543245E+00 | -1.570309E+00 |
| 7 | 0 | -9.510008E-02 | 6.241214E-02 | -1.284175E-01 | 2.124838E-01 | -2.472751E-01 | 1.877763E-01 | -8.583508E-02 |
| 8 | 0 | -6.188089E-02 | -1.376293E-02 | 9.993203E-02 | -1.776434E-01 | 1.841311E-01 | -1.049806E-01 | 3.276377E-02 |
| 9 | -6 | -6.111057E-02 | -1.737701E-03 | 4.210796E-02 | -5.357525E-02 | 4.314689E-02 | -1.992599E-02 | 5.121228E-03 |
| 10 | 0 | -4.790255E-02 | -2.110406E-02 | 2.77818E-02 | -2.745452E-02 | 1.630409E-02 | -5.460821E-03 | 1.023742E-03 |
| 11 | 0 | -9.157841E-02 | 3.635774E-02 | -1.920033E-02 | 6.152359E-03 | -8.422575E-04 | -2.881454E-05 | 2.266185E-05 |
| 12 | 0 | -2.91021E-01 | 1.704165E-01 | -6.164386E-02 | 1.424323E-02 | -2.130098E-03 | 2.059452E-04 | -1.247888E-05 |
| 13 | -10.58352 | -1.090455E-01 | 5.449575E-02 | -1.594843E-02 | 2.94643E-03 | -3.658126E-04 | 3.089347E-05 | -1.704859E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.314307E-02 | -1.286694E-03 |
| 3 | 1.767026E-02 | -1.73168E-03 |
| 4 | 1.325383E-02 | -1.546597E-03 |
| 5 | 7.619823E-01 | -1.132203E-01 |
| 6 | 5.459317E-01 | -8.174229E-02 |
| 7 | 2.172014E-02 | -2.371466E-03 |
| 8 | -5.282316E-03 | 3.450721E-04 |
| 9 | -6.904365E-04 | 3.841306E-05 |
| 10 | -1.003743E-04 | 4.007943E-06 |
| 11 | -2.477601E-06 | 8.927946E-08 |
| 12 | 4.323906E-07 | -6.55725E-09 |
| 13 | 5.518661E-08 | -7.898252E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 4.6 | mm | 0.092 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
