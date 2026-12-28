# Camera lens, 9 elements, 23.707 mm, f/2.12

- lens: US11209662B2/example-1
- source: US11209662B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.707
- f_number: 2.12
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 6 aspheric surfaces. The focal length is 23.707 mm at f/2.12, with a half field of 30.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.25016 | 0.9 | 1.78472 / 25.68 | element 1 |
| 2 | 23.95229 | 5.38 | air |  |
| 3 | 17.30507 | 1.92 | 1.83481 / 42.72 | element 2 |
| 4 | 69.1148 | 0.8 | air |  |
| 5 | infinity | 7.5 | air | stop |
| 6 | -11.70192 | 0.9 | 1.92286 / 18.9 | element 3 |
| 7 | -267.5631 | 0.25 | air |  |
| 8 | -957.12915 | 3.78 | 2.001 / 29.13 | element 4 |
| 9 | -14.26798 | 0.2 | air |  |
| 10 | 25.33378 | 3.51 | 1.77377 / 47.17 | element 5, asphere |
| 11 | 522.71357 | 3.44 | air | asphere |
| 12 | -8.11531 | 1.49 | 1.6935 / 53.18 | element 6, asphere |
| 13 | -8.63872 | 0.52 | air | asphere |
| 14 | -68.06476 | 2.41 | 1.69895 / 30.13 | element 7 |
| 15 | -33.33874 | 2.84 | air |  |
| 16 | -16.18915 | 1.1 | 1.82115 / 24.06 | element 8, asphere |
| 17 | 159.5412 | 0.5 | air | asphere |
| 18 | 109.18792 | 2.09 | 2.001 / 29.13 | element 9 |
| 19 | infinity | 2.5 | air |  |
| 20 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.311789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | -3.9833731E-04 | 4.1596326E-04 | -8.1807875E-05 | -3.4486377E-05 | 1.8406738E-05 | -1.7093504E-06 | -6.7955338E-07 |
| 11 | -1 | -4.6818181E-04 | 5.7542796E-04 | -1.3197868E-04 | -7.094409E-06 | 7.7042688E-06 | -9.0712684E-07 | -9.2945306E-08 |
| 12 | -1 | -3.1142286E-04 | 2.2350938E-03 | -5.2850919E-04 | -3.2918743E-05 | 3.8552327E-05 | -2.2328332E-06 | -1.2314991E-06 |
| 13 | -1 | -3.4195295E-04 | 2.415361E-03 | -6.5449268E-04 | -1.3340682E-05 | 4.243139E-05 | -3.6104163E-06 | -1.1981565E-06 |
| 16 | -1 | -4.3063658E-03 | 1.534267E-03 | -1.7303681E-04 | -2.8729549E-05 | 1.5042998E-05 | -1.803469E-06 | -2.4265182E-07 |
| 17 | -1 | -4.1304319E-03 | 6.8085769E-04 | 9.2160698E-05 | -3.6696711E-05 | 2.846325E-06 | 1.7513732E-07 | -1.069947E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 1.6623252E-07 | 2.3916071E-09 | -4.443747E-09 | 3.1032405E-10 | 5.0068234E-11 | -6.8210069E-12 | -1.4835636E-13 |
| 11 | 2.9087983E-08 | -1.9402948E-09 | -1.7023942E-10 | 5.2164123E-11 | -3.9193369E-12 | -2.9128246E-13 | 5.9057021E-14 |
| 12 | 1.2947987E-07 | 2.1975456E-08 | -3.0493378E-09 | -2.3413982E-10 | 3.9723899E-11 | 1.5048213E-12 | -3.0228728E-13 |
| 13 | 1.6420913E-07 | 1.8460565E-08 | -3.4450163E-09 | -1.5823528E-10 | 4.0229621E-11 | 8.007881E-13 | -2.828877E-13 |
| 16 | 8.2218458E-08 | -3.0018118E-09 | -1.2904883E-09 | 1.4390975E-10 | 6.2562404E-12 | -1.6261458E-12 | 1.6228762E-14 |
| 17 | 2.1367836E-08 | -2.6175713E-10 | -4.493457E-10 | 3.4711659E-11 | 4.1584168E-12 | -5.7426998E-13 | -2.4546756E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | 5.6165184E-14 | -1.2131524E-15 | -1.7053253E-16 | 7.4268618E-18 |
| 11 | -1.2477036E-15 | -2.1811209E-16 | 1.1787594E-17 | -9.767936E-20 |
| 12 | -5.4967256E-15 | 1.270362E-15 | 9.2990381E-18 | -2.3219033E-18 |
| 13 | -1.7454987E-15 | 1.0753843E-15 | 2.2370817E-18 | -1.8376402E-18 |
| 16 | 8.8266973E-15 | -3.3342061E-16 | -1.5554742E-17 | 8.1553202E-19 |
| 17 | 2.7564294E-15 | -5.6800312E-17 | -5.7133904E-18 | 2.0906891E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.707 | mm | 0.0948 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from surface 19, plane plates counted as thickness / index |  | 3.669 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.8 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, surface
  of the back focus.
- The printed Bf is measured in air from the flat rear face of the last lens (surface 19).
