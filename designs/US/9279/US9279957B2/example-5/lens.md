# Miniature camera lens, 5 elements, 5.383 mm, f/3.3

- lens: US9279957B2/example-5
- source: US9279957B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.383
- f_number: 3.3
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 5.383
mm at f/3.3, with a half field of 32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 3.3 (focal length divided by entrance pupil diameter).
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.051 | air | stop |
| 2 | 1.49515 | 0.528 | 1.52999 / 56.56 | element 1, asphere |
| 3 | 60.77184 | 0.199 | air | asphere |
| 4 | -4.84638 | 0.357 | 1.62053 / 23.49 | element 2, asphere |
| 5 | -43.29513 | 0.699 | air | asphere |
| 6 | -2.99319 | 0.434 | 1.59391 / 49.91 | element 3, asphere |
| 7 | -6.53278 | 0.507 | air | asphere |
| 8 | 50.46015 | 0.408 | 1.63400 / 23.46 | element 4, asphere |
| 9 | -7.51004 | 0.408 | air | asphere |
| 10 | 593.76473 | 0.923 | 1.53001 / 56.22 | element 5, asphere |
| 11 | 2.08206 | 0.49 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 | filter or cover glass |
| 13 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -21.389432 | -1.0267663E-01 | 1.7897563E+01 | -1.5158801E+02 | 6.6286415E+02 | -1.697675E+03 | 2.4194257E+03 | -1.2223569E+03 | -1.3828394E+03 | 1.8260521E+03 | 1.0723277E+03 | -3.3053621E+03 | 2.3423952E+03 | -5.8111471E+02 |
| 3 | -24.463409 | -3.904121E-01 | 4.0052266E+00 | -2.1148635E+01 | 6.2289021E+01 | -9.4538981E+01 | 2.5529698E+01 | 1.3316391E+02 | -1.4192396E+02 | -1.1347952E+02 | 3.2141734E+02 | -2.3939069E+02 | 6.6971227E+01 | -2.6703722E+00 |
| 4 | -17.964387 | -2.2175122E-01 | 3.3423785E+00 | -1.7454682E+01 | 5.0919604E+01 | -8.9729985E+01 | 1.228524E+02 | -2.2875514E+02 | 4.5505375E+02 | -5.3679205E+02 | 2.120909E+02 | 1.9053377E+02 | -2.3237645E+02 | 7.0636574E+01 |
| 5 | -2.000009 | 5.6854527E-01 | -3.4226924E+00 | 1.040256E+01 | -1.1133571E+01 | 2.1500607E+01 | -2.2710694E+02 | 9.1107123E+02 | -1.8285964E+03 | 2.0581302E+03 | -1.2579251E+03 | 3.0914362E+02 | 4.7146969E+01 | -2.9547676E+01 |
| 6 | -26.208594 | 7.8860175E-02 | 4.7868189E-01 | -7.5572534E+00 | 2.0822296E+01 | -2.6658282E+01 | 2.8305679E+01 | -4.7548393E+01 | 5.9054836E+01 | -1.8828966E+01 | -3.5248371E+01 | 4.2435823E+01 | -1.8290064E+01 | 2.846694E+00 |
| 7 | -10.6721497 | 3.4790043E-01 | -9.8298115E-01 | -2.586064E-01 | 4.6994403E+00 | -1.2069102E+01 | 1.630311E+01 | -6.7045527E+00 | -1.0690993E+01 | 1.406513E+01 | -2.5050978E+00 | -4.9360364E+00 | 3.3044009E+00 | -6.4158617E-01 |
| 8 | -2.000009 | 1.5584533E+00 | -5.1194578E+00 | 8.3678644E+00 | -5.1432685E+00 | -7.3674345E+00 | 1.57422E+01 | -7.0947737E+00 | -6.27432E+00 | 7.3922937E+00 | -9.2086714E-01 | -1.9938065E+00 | 1.0908279E+00 | -1.7764775E-01 |
| 9 | 7.38e-05 | 2.718908E+00 | -1.0777028E+01 | 2.3377037E+01 | -3.1810995E+01 | 2.5731143E+01 | -9.6217351E+00 | -1.8332456E+00 | 3.712749E+00 | -1.8038088E+00 | 5.5403288E-01 | -1.7220626E-01 | 4.774796E-02 | -6.1655701E-03 |
| 10 | -7.093909 | 1.7935727E+00 | -7.1108136E+00 | 1.1171314E+01 | -7.9572204E+00 | 4.5223696E-01 | 3.4692255E+00 | -2.7055463E+00 | 1.0735499E+00 | -3.3573962E-01 | 1.1700521E-01 | -3.4085774E-02 | 5.385431E-03 | -3.0259102E-04 |
| 11 | -5.470175 | 3.3246433E-01 | -1.6285435E+00 | 2.2207558E+00 | -1.1847462E+00 | -9.6421125E-02 | 4.1762268E-01 | -1.4875831E-01 | -3.5185903E-02 | 3.5722896E-02 | -4.6193567E-03 | -2.6225916E-03 | 9.5957509E-04 | -9.4718795E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.383 | mm | 0.0215 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
