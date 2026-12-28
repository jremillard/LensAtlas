# Miniature camera lens, 6 elements, 4.361 mm, f/2.05

- lens: US12449638B2/table-13
- source: US12449638B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.361
- f_number: 2.05
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.361 mm at f/2.05, with a half field
of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.049 | air | stop in the patent, stop |
| 2 | 1.951 | 1.187 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -12.565 | 0.034 | air | 2 in the patent, asphere |
| 4 | -1134.247 | 0.167 | 1.6701 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 6.007 | 0.281 | air | 4 in the patent, asphere |
| 6 | -364.409 | 0.144 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 5.829 | 0.371 | air | 6 in the patent, asphere |
| 8 | 21.464 | 0.252 | 1.5876 / 29.04 | 7 in the patent, element 4, asphere |
| 9 | -8.451 | 1.036 | air | 8 in the patent, asphere |
| 10 | 5.733 | 0.52 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | 9.498 | 0.562 | air | 10 in the patent, asphere |
| 12 | -4.34 | 0.25 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 41.376 | 0.073 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.15 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35301 | -4.4276E-04 | 4.0844E-02 | -2.193E-01 | 7.0198E-01 | -1.3814E+00 | 1.6901E+00 | -1.2536E+00 |
| 3 | 59.15 | 9.6721E-02 | -7.9506E-01 | 4.7537E+00 | -1.8673E+01 | 4.673E+01 | -7.307E+01 | 6.8925E+01 |
| 4 | 5000 | 8.6097E-02 | -7.0225E-01 | 4.4304E+00 | -1.8318E+01 | 4.7976E+01 | -7.7759E+01 | 7.5429E+01 |
| 5 | 19.192 | 5.1987E-02 | -4.4394E-01 | 3.6E+00 | -1.6351E+01 | 4.5353E+01 | -7.7402E+01 | 7.9408E+01 |
| 6 | 30000 | 9.3517E-02 | -3.173E-01 | 2.4385E+00 | -8.844E+00 | 1.8775E+01 | -2.4353E+01 | 1.9011E+01 |
| 7 | -13.872 | 6.3882E-03 | 3.207E-01 | -1.462E+00 | 5.3488E+00 | -1.3411E+01 | 2.1239E+01 | -2.028E+01 |
| 8 | 395.89 | -2.0756E-01 | 6.1525E-01 | -3.1203E+00 | 9.9275E+00 | -2.0483E+01 | 2.6975E+01 | -2.1954E+01 |
| 9 | -266.73 | -1.7632E-01 | 1.42E-01 | -2.3774E-01 | 1.2559E-01 | 3.9251E-01 | -1.045E+00 | 1.1349E+00 |
| 10 | -76.982 | -2.2197E-02 | -7.9937E-03 | -1.2598E-03 | 1.3259E-03 | -9.2913E-04 | 7.2043E-04 | -2.5711E-04 |
| 11 | -78.175 | -9.1908E-02 | 1.0143E-01 | -1.0052E-01 | 6.3274E-02 | -2.5457E-02 | 6.4828E-03 | -1.0043E-03 |
| 12 | -13.44 | -2.949E-01 | 3.3072E-01 | -2.5187E-01 | 1.3453E-01 | -4.8313E-02 | 1.115E-02 | -1.5702E-03 |
| 13 | 213.55 | 1.4143E-03 | -3.9592E-02 | 3.7584E-02 | -1.8058E-02 | 5.1874E-03 | -9.3353E-04 | 1.0289E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.1613E-01 | -9.0513E-02 |
| 3 | -3.5845E+01 | 7.8907E+00 |
| 4 | -4.0114E+01 | 8.9942E+00 |
| 5 | -4.4971E+01 | 1.0811E+01 |
| 6 | -8.1881E+00 | 1.491E+00 |
| 7 | 1.0663E+01 | -2.3751E+00 |
| 8 | 1.0041E+01 | -1.9736E+00 |
| 9 | -6.1688E-01 | 1.4038E-01 |
| 10 | 4.1529E-05 | -2.5428E-06 |
| 11 | 8.6187E-05 | -3.1402E-06 |
| 12 | 1.2242E-04 | -4.045E-06 |
| 13 | -6.3486E-06 | 1.6848E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.361 | mm | 0.0174 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.184 | mm | 0.0255 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.835 | mm | 0.0707 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.503 | mm | 0.084 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.288 | mm | 0.0823 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.553 | mm | 0.164 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.309 | mm | 0.0585 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.5 deg | 3.1 | mm | 0.062 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -8.91658): patent computes element focal lengths near
  550 nm; -8.917 vs -8.835.
- **Doubtful value** `f_element5` (calculated 20.7401): same, 20.74 vs 20.553.
- **Doubtful value** `ih` (calculated 2.95964): IH 3.100 is the same value in every column of TABLE
  17 (sensor size); this comparative lens reaches about 2.96-3.0 at 31.5 deg and the real chief ray
  fails above about 30 deg; coefficients match TABLE 14.
