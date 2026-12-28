# Wide-angle lens, 8 elements, 4.16 mm, f/2.36

- lens: US11531189B2/example-1
- source: US11531189B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.36
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 16 aspheric surfaces. The focal length is 4.16 mm at f/2.36, with a half field of
50.5 degrees.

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
- Half field: 50.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1136 | air | stop in the patent, stop |
| 2 | 2.8511 | 0.2744 | 1.55 / 56.11 | 1 in the patent, element 1, asphere |
| 3 | 3.3802 | 0.0866 | air | 2 in the patent, asphere |
| 4 | 2.7 | 0.2305 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.8 | 0.2038 | air | 4 in the patent, asphere |
| 6 | -60.8528 | 0.5386 | 1.76 / 45.6 | 5 in the patent, element 3, asphere |
| 7 | -2.0402 | 0.025 | air | 6 in the patent, asphere |
| 8 | 5.8253 | 0.2 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 2.5706 | 0.7661 | air | 8 in the patent, asphere |
| 10 | -2.0052 | 0.2025 | 1.55 / 56.11 | 9 in the patent, element 5, asphere |
| 11 | -2.7335 | 0.1961 | air | 10 in the patent, asphere |
| 12 | -1.3129 | 0.4242 | 1.55 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | -1.287 | 0.025 | air | 12 in the patent, asphere |
| 14 | 3.1342 | 0.7035 | 1.64 / 25.92 | 13 in the patent, element 7, asphere |
| 15 | 4.0563 | 0.7409 | air | 14 in the patent, asphere |
| 16 | -8.2533 | 0.3 | 1.55 / 23.84 | 15 in the patent, element 8, asphere |
| 17 | 6.2335 | 0.5859 | air | 16 in the patent, asphere |
| 18 | infinity | 0.11 | 1.52 / 64.17 | 17 in the patent |
| 19 | infinity | 0.187 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.5568 | -6.4943E-02 | 1.4761E-01 | -1.1619E+00 | 4.9048E+00 | -1.2659E+01 | 2.0242E+01 | -1.9546E+01 |
| 3 | -27.5788 | -6.7824E-03 | -2.6937E-01 | 1.7303E+00 | -7.6773E+00 | 2.1909E+01 | -3.892E+01 | 4.1558E+01 |
| 4 | -3.6048 | -1.1225E-01 | -6.7322E-03 | -2.6142E-01 | 1.3685E+00 | -4.4649E+00 | 9.5608E+00 | -1.2856E+01 |
| 5 | 1.4599 | -5.8676E-02 | -1.6966E-01 | 7.9734E-01 | -3.0026E+00 | 7.1247E+00 | -1.0558E+01 | 9.4519E+00 |
| 6 | 99 | -2.2299E-02 | 1.7365E-02 | -8.5743E-02 | 1.329E-01 | 7.4888E-02 | -5.8302E-01 | 8.4386E-01 |
| 7 | -0.1904 | -1.8118E-02 | 6.7292E-02 | -2.2416E-01 | 2.4188E-01 | -5.8259E-02 | -9.4352E-02 | 6.9236E-02 |
| 8 | 13.7259 | -1.7879E-01 | 4.0774E-01 | -9.6596E-01 | 1.4889E+00 | -1.5501E+00 | 1.0857E+00 | -4.8315E-01 |
| 9 | -0.5113 | -1.8354E-01 | 2.9214E-01 | -4.634E-01 | 5.0785E-01 | -3.7189E-01 | 1.775E-01 | -4.9619E-02 |
| 10 | -0.016 | -2.3462E-01 | 5.2151E-01 | -1.1905E+00 | 2.0374E+00 | -2.1238E+00 | 1.3775E+00 | -5.5426E-01 |
| 11 | -0.2236 | -2.2307E-01 | 4.5036E-01 | -7.0724E-01 | 7.6022E-01 | -4.8634E-01 | 1.8672E-01 | -4.3048E-02 |
| 12 | -1.081 | 2.2394E-01 | -1.7879E-01 | 1.745E-01 | -1.9064E-01 | 1.6209E-01 | -8.856E-02 | 2.9081E-02 |
| 13 | -1.0021 | 1.5104E-01 | -2.1992E-01 | 2.8353E-01 | -2.1206E-01 | 9.9205E-02 | -3.0006E-02 | 5.7605E-03 |
| 14 | -0.6308 | -1.0018E-01 | -1.2424E-02 | 4.3826E-02 | -2.5701E-02 | 8.1114E-03 | -1.5976E-03 | 2.0004E-04 |
| 15 | -58.5492 | 2.0637E-03 | -3.934E-02 | 2.9513E-02 | -1.0719E-02 | 2.2858E-03 | -3.031E-04 | 2.4765E-05 |
| 16 | 0.6124 | -5.3845E-03 | 5.2523E-03 | -1.7555E-03 | 2.9635E-04 | -2.6996E-05 | 1.3275E-06 | -3.1164E-08 |
| 17 | -0.6602 | -2.4149E-02 | 9.1168E-03 | -2.6883E-03 | 4.7519E-04 | -5.4557E-05 | 4.1244E-06 | -1.9561E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.0447E+01 | -2.3749E+00 |
| 3 | -2.4226E+01 | 5.85E+00 |
| 4 | 9.7107E+00 | -3.1604E+00 |
| 5 | -4.69E+00 | 9.8681E-01 |
| 6 | -5.2678E-01 | 1.2519E-01 |
| 7 | -4.4645E-03 | -3.949E-03 |
| 8 | 1.2226E-01 | -1.3413E-02 |
| 9 | 6.3145E-03 | -8.4977E-05 |
| 10 | 1.2771E-01 | -1.2929E-02 |
| 11 | 5.6168E-03 | -3.2982E-04 |
| 12 | -5.2627E-03 | 4.0397E-04 |
| 13 | -6.4699E-04 | 3.2782E-05 |
| 14 | -1.4792E-05 | 4.9375E-07 |
| 15 | -1.1489E-06 | 2.3249E-08 |
| 16 | 1.6013E-10 | 3.6984E-12 |
| 17 | 5.2138E-09 | -5.9154E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.2 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 59.11 | mm | 0.473 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.29 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.61 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.64 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.5 deg | 5.15 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element1` (calculated 27.9701), `f_element2` (calculated 58.6233),
  `f_element6` (calculated 17.4138): computed with more exact indices than the two-decimal ones
  printed.
- **Doubtful value** `ih` (calculated 5.02149): the printed height may be that of the image sensor,
  or a rounded field angle.
