# Miniature camera lens, 5 elements, 3.781 mm, f/2.88

- lens: US8654242B2/example-4
- source: US8654242B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.781
- f_number: 2.88
- half_field_deg: 37.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.781 mm at f/2.88, with a half field of 37.48 degrees.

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
- Half field: 37.482 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.203 | 0.55 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -6.447 | 0.05 | air | asphere |
| 4 | 3.388 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.497 | 0.649 | air | asphere |
| 6 | -231.634 | 0.728 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.374 | 0.469 | air | asphere |
| 8 | -3.121 | 0.483 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.167 | 0.229 | air | asphere |
| 10 | -4.421 | 0.4 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 1.266 | 0.519 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.069639 | 8.2743E-04 | -1.9487E-02 | 2.3559E-02 | -4.9826E-03 | 2.4339E-03 | -8.3051E-03 |
| 3 | 22.537 | 2.69E-02 | 8.7462E-03 | 1.371E-02 | 1.9079E-02 | -1.4961E-02 | 3.0707E-03 |
| 4 | -16.249 | -8.668E-02 | 8.5639E-02 | -3.0127E-02 | 8.3691E-03 | 1.1855E-02 | -4.9716E-03 |
| 5 | -4.9556 | -4.1426E-03 | 3.2237E-02 | -2.673E-02 | 2.1868E-02 | -9.3368E-03 | 3.5305E-03 |
| 6 | -30 | -7.0365E-03 | 1.8045E-03 | 1.5331E-02 | -2.4917E-03 | -1.3829E-03 | 4.6565E-04 |
| 7 | -2.0568 | -2.564E-02 | -4.7811E-03 | 4.1108E-03 | 4.3661E-03 | 1.0528E-04 | -1.7014E-04 |
| 8 | 2.6216 | 2.0248E-02 | 1.5794E-02 | -5.4001E-03 | -4.2137E-03 | 3.3777E-03 | -8.526E-04 |
| 9 | -4.8364 | -1.6483E-02 | 3.7793E-02 | -1.1137E-02 | 4.8893E-04 | -7.5359E-05 | 4.5712E-05 |
| 10 | -4.3417 | -6.8871E-02 | 2.2296E-02 | -6.0629E-04 | -7.4334E-04 | 1.5202E-04 | -9.9989E-06 |
| 11 | -8.6535 | -6.1579E-02 | 1.837E-02 | -4.0568E-03 | 3.625E-04 | -8.8422E-06 | 1.5622E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.781 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.92 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.482 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
