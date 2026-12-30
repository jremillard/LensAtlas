# Miniature camera lens, 5 elements, 3.86 mm, f/2

- lens: US11131835B2/example-8
- source: US11131835B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.86 mm at f/2, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4224 | air | stop |
| 2 | 1.2185 | 0.6068 | 1.544 / 55.86 | element 1, asphere |
| 3 | 4.1789 | 0.081 | air | asphere |
| 4 | 7.3956 | 0.2058 | 1.671 / 19.48 | element 2, asphere |
| 5 | 3.1132 | 0.3163 | air | asphere |
| 6 | infinity | 0.2923 | 1.661 / 20.37 | element 3, asphere |
| 7 | infinity | 0.4177 | air | asphere |
| 8 | -3.1765 | 0.6512 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1894 | 0.3249 | air | asphere |
| 10 | -5.7306 | 0.4 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.6600 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.3038393 | -6.024145E-02 | 6.690535E-01 | -2.692968E+00 | 6.367578E+00 | -8.615689E+00 | 6.267278E+00 | -1.91E+00 | 0 | 0 |
| 3 | 0 | -1.325889E-01 | 3.237328E-01 | -9.35881E-01 | 2.288232E+00 | -2.996831E+00 | 1.691803E+00 | -3.154614E-01 | 0 | 0 |
| 4 | -8.269059 | -1.643777E-01 | 4.765472E-01 | -5.033036E-01 | 5.494091E-01 | -2.017872E-01 | -6.117702E-01 | 5.440036E-01 | 0 | 0 |
| 5 | -3.761383 | 2.836835E-02 | -3.011491E-01 | 4.032279E+00 | -1.46741E+01 | 3.031211E+01 | -3.373969E+01 | 1.629804E+01 | 0 | 0 |
| 6 | 0 | 9.58981E-03 | -3.365808E+00 | 2.916525E+01 | -1.545314E+02 | 5.160972E+02 | -1.088768E+03 | 1.405166E+03 | -1.010492E+03 | 3.085E+02 |
| 7 | 0 | -2.077573E-01 | 6.503287E-01 | -3.969239E+00 | 1.389328E+01 | -2.924138E+01 | 3.806304E+01 | -2.959642E+01 | 1.251031E+01 | -2.206747E+00 |
| 8 | 0 | 1.188154E-02 | -2.776883E-01 | 5.041854E-01 | -6.513327E-01 | 6.744085E-01 | -4.458442E-01 | 1.698094E-01 | -3.419341E-02 | 2.836214E-03 |
| 9 | -7.498539 | -2.988542E-01 | 5.716588E-01 | -1.034195E+00 | 1.266817E+00 | -9.264902E-01 | 4.055453E-01 | -1.045649E-01 | 1.464379E-02 | -8.586772E-04 |
| 10 | -0.8322344 | -8.770013E-02 | -8.810056E-02 | 1.950804E-01 | -1.357825E-01 | 5.116958E-02 | -1.153711E-02 | 1.559507E-03 | -1.16897E-04 | 3.741954E-06 |
| 11 | -8.10848 | -1.385028E-01 | 7.321331E-02 | -2.643958E-02 | 5.385339E-03 | -1.421085E-04 | -2.235068E-04 | 5.459517E-05 | -5.314718E-06 | 1.908829E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
