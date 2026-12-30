# Miniature camera lens, 5 elements, 3.84 mm, f/2

- lens: US11131835B2/example-7
- source: US11131835B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.84 mm at f/2, with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4039 | air | stop |
| 2 | 1.2331 | 0.5926 | 1.544 / 55.86 | element 1, asphere |
| 3 | 4.4593 | 0.0832 | air | asphere |
| 4 | 7.1198 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 3.0207 | 0.2947 | air | asphere |
| 6 | infinity | 0.3167 | 1.661 / 20.37 | element 3, asphere |
| 7 | infinity | 0.4208 | air | asphere |
| 8 | -3.7380 | 0.6692 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1355 | 0.255 | air | asphere |
| 10 | -4.9685 | 0.4149 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.5299 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2776046 | -2.347455E-02 | 3.974147E-01 | -1.653135E+00 | 4.136272E+00 | -5.911851E+00 | 4.534197E+00 | -1.45E+00 | 0 | 0 |
| 3 | 0 | -5.522808E-02 | -2.325356E-01 | 1.521647E+00 | -3.962309E+00 | 5.848236E+00 | -4.707164E+00 | 1.518074E+00 | 0 | 0 |
| 4 | 9.997729 | -1.647363E-01 | 4.720793E-01 | -5.343987E-01 | 5.348554E-01 | -1.476397E-01 | -4.039318E-01 | 2.793116E-01 | 0 | 0 |
| 5 | -3.768602 | -1.278209E-02 | 9.002267E-02 | 1.672329E+00 | -6.849645E+00 | 1.548029E+01 | -1.84046E+01 | 9.536054E+00 | 0 | 0 |
| 6 | 0 | 3.210278E-02 | -3.453674E+00 | 3.032077E+01 | -1.632323E+02 | 5.53798E+02 | -1.185504E+03 | 1.551227E+03 | -1.130539E+03 | 3.5E+02 |
| 7 | 0 | -1.546732E-01 | 4.044886E-01 | -2.813012E+00 | 1.02688E+01 | -2.178576E+01 | 2.802871E+01 | -2.117238E+01 | 8.560366E+00 | -1.423785E+00 |
| 8 | 0 | 4.214229E-02 | -3.399513E-01 | 6.799886E-01 | -9.334996E-01 | 8.435352E-01 | -4.459325E-01 | 1.284441E-01 | -1.781859E-02 | 8.241165E-04 |
| 9 | -5.746661 | -1.646906E-01 | 2.470854E-01 | -4.80628E-01 | 6.482495E-01 | -4.883146E-01 | 2.121066E-01 | -5.321488E-02 | 7.159626E-03 | -3.992068E-04 |
| 10 | -0.8585933 | -7.10254E-02 | -1.399207E-01 | 2.5905E-01 | -1.772498E-01 | 6.752769E-02 | -1.559452E-02 | 2.175661E-03 | -1.691344E-04 | 5.633624E-06 |
| 11 | -8.108418 | -1.461866E-01 | 8.385831E-02 | -3.488984E-02 | 9.256221E-03 | -1.240191E-03 | -2.782825E-05 | 3.369285E-05 | -4.128892E-06 | 1.647107E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
