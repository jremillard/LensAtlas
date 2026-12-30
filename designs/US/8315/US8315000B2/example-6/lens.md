# Optical disc lens or collimator, 4 elements, 4.91 mm, f/2.47

- lens: US8315000B2/example-6
- source: US8315000B2
- example: Example 6, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.91 mm at f/2.47.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 5.024 | 1.13 | 1.48749 / 70.2 | element 1, asphere |
| 3 | -2.429 | 0.09 | air | asphere |
| 4 | 4.877 | 0.5 | 1.6134 / 44.3 | element 2, asphere |
| 5 | 1.779 | 0.87 | air | asphere |
| 6 | -6.155 | 1.37 | 1.53175 / 56 | element 3, asphere |
| 7 | -1.52 | 0.09 | air | asphere |
| 8 | 5.094 | 1.02 | 1.53175 / 56 | element 4, asphere |
| 9 | 1.352 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 1.93593 | -2.6058E-02 | -9.68466E-03 | -9.52415E-04 | -2.00758E-03 | 0 |
| 3 | 1.18034 | 5.29555E-03 | 3.06046E-03 | -2.34041E-03 | 1.56837E-04 | 0 |
| 4 | -20 | -4.14964E-02 | 1.62918E-02 | -1.24687E-03 | -1.17536E-04 | 0 |
| 5 | -3.47888 | -9.91862E-03 | 6.03017E-03 | 7.2058E-05 | -1.78463E-04 | 0 |
| 6 | -7.45472 | 3.29123E-02 | -9.01053E-03 | 2.01732E-03 | -1.31554E-04 | 0 |
| 7 | -3.57546 | -1.88601E-02 | 4.33752E-03 | -3.80074E-04 | 1.3468E-05 | 1.7109E-05 |
| 8 | 0.622879 | -4.94008E-02 | 6.13819E-03 | -7.49483E-04 | 8.1075E-05 | -4.869E-06 |
| 9 | -4.79668 | -2.51886E-02 | 3.9691E-03 | -5.7668E-04 | 4.6734E-05 | -1.655E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.65 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
