# Miniature camera lens, 5 elements, 3.94 mm, f/1.8

- lens: US11131835B2/example-4
- source: US11131835B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 1.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.94 mm at f/1.8, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5172 | air | stop |
| 2 | 1.3536 | 0.6868 | 1.544 / 55.86 | element 1, asphere |
| 3 | 4.9422 | 0.0888 | air | asphere |
| 4 | 6.4427 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.9394 | 0.3834 | air | asphere |
| 6 | infinity | 0.3 | 1.661 / 20.37 | element 3, asphere |
| 7 | infinity | 0.4324 | air | asphere |
| 8 | -8.7094 | 0.7383 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1450 | 0.1566 | air | asphere |
| 10 | -5.0930 | 0.4897 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.3156 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5834 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3623652 | -2.301663E-02 | 2.776364E-01 | -8.602113E-01 | 1.6176E+00 | -1.739619E+00 | 1.009875E+00 | -2.44E-01 | 0 | 0 |
| 3 | 0 | -1.015925E-01 | 1.737286E-01 | -1.673985E-01 | 2.432356E-02 | 2.378096E-01 | -3.131118E-01 | 1.152604E-01 | 0 | 0 |
| 4 | 0.5620871 | -1.775225E-01 | 4.856179E-01 | -7.281898E-01 | 7.974302E-01 | -4.054231E-01 | -8.529055E-02 | 1.194529E-01 | 0 | 0 |
| 5 | -5.603531 | -4.692701E-02 | 3.477112E-01 | -1.704941E-01 | -9.603807E-01 | 3.441896E+00 | -4.511002E+00 | 2.277353E+00 | 0 | 0 |
| 6 | 0 | -9.478357E-02 | -9.089195E-01 | 5.950122E+00 | -2.38249E+01 | 5.858529E+01 | -8.799711E+01 | 7.714298E+01 | -3.487274E+01 | 5.630094E+00 |
| 7 | 0 | -1.629287E-01 | 2.67163E-01 | -1.37618E+00 | 3.794339E+00 | -6.071245E+00 | 5.750399E+00 | -3.047796E+00 | 7.975242E-01 | -7.362294E-02 |
| 8 | 0 | 2.213665E-02 | -1.64767E-01 | 2.553021E-01 | -2.808731E-01 | 2.064987E-01 | -9.154503E-02 | 2.346485E-02 | -3.221564E-03 | 1.843476E-04 |
| 9 | -5.863885 | -1.400553E-01 | 1.942153E-01 | -2.696324E-01 | 2.853964E-01 | -1.78286E-01 | 6.493708E-02 | -1.365712E-02 | 1.537816E-03 | -7.173496E-05 |
| 10 | -0.3340484 | -1.313673E-01 | 1.655381E-02 | 8.276029E-02 | -6.51815E-02 | 2.440675E-02 | -5.332544E-03 | 6.958247E-04 | -5.04618E-05 | 1.570298E-06 |
| 11 | -8.395325 | -1.216473E-01 | 7.688223E-02 | -3.604905E-02 | 1.186768E-02 | -2.695108E-03 | 4.04608E-04 | -3.747776E-05 | 1.906639E-06 | -4.00167E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
- A12 and A18 of surface 10 are printed as 2.440675E+02 and -5.046180E+05. The minus signs of the
  exponents are missing: with 2.440675E-02 and -5.046180E-05 the rays meet, and the other examples
  have values of this size.
