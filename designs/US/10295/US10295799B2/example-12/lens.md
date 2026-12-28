# Camera lens, 4 elements, 6.68 mm, f/2.6

- lens: US10295799B2/example-12
- source: US10295799B2
- example: Example 12, TABLE-US-00023 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.68
- f_number: 2.6
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 5 aspheric surfaces. The focal length is 6.68 mm at f/2.6,
with a half field of 28.9 degrees.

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
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6913 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.45 | air |  |
| 3 | -5.5642 | 0.83 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.0654 | 0.5 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | -13.0359 | 2.2167 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -6.7842 | 0.1 | air | asphere |
| 8 | 2.868 | 3 | 1.53114 / 55.44 | element 4, asphere |
| 9 | infinity | 1.2 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.4398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 1.7217507E-02 | -5.8682325E-02 | 1.1373986E-01 | -1.1320657E-01 | 5.7544946E-02 | -1.1839906E-02 | 0 |
| 6 | -1 | -1.6043525E-02 | 5.0504212E-02 | -1.3232249E-01 | 1.3400484E-01 | -6.6601322E-02 | 8.2667145E-03 | 6.7153208E-04 |
| 7 | -1 | -1.0640996E-01 | 3.9070752E-02 | -1.8395045E-02 | 2.1155696E-02 | -1.4474219E-02 | 3.0742957E-03 | 2.4774994E-05 |
| 8 | 0.1600226 | -9.319464E-02 | 6.7001106E-03 | 3.2184216E-02 | -1.9215208E-02 | 2.382939E-03 | 3.2757586E-04 | 6.1895039E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 7.7424426E-04 | 3.7833671E-04 | -1.4561425E-06 | -5.6211589E-05 | -5.4419047E-05 | -1.9668222E-04 | 9.6127817E-05 |
| 7 | 2.46319E-05 | -1.1431849E-06 | -7.8943347E-06 | -1.3698634E-06 | -1.6397874E-06 | -1.2692899E-07 | -2.297522E-07 |
| 8 | -8.5637772E-07 | -1.9073726E-05 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | -1.8305285E-05 | -2.0204082E-05 | 1.5979814E-05 | -1.7745003E-06 |
| 7 | 2.6834493E-07 | 9.5957292E-09 | -9.6671586E-09 | -6.194442E-09 |
| 8 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.68 | mm | 0.0267 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
