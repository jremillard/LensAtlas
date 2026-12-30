# Miniature camera lens, 6 elements, 5.26 mm

- lens: US10131278B2/example-4
- source: US10131278B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera,
vehicle-mounted camera, sensing device, and vehicle-mounted sensing device". It has 6 elements and 8
aspheric surfaces. The focal length is 5.26 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.142 | 0.75 | 1.48749 / 70.24 | element 1 |
| 2 | 3.23 | 0.91 | air |  |
| 3 | 10.703 | 1.53 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 6.773 | 0.25 | air | asphere |
| 5 | infinity | 0.38 | air | stop |
| 6 | 64.169 | 4 | 1.83481 / 42.72 | element 3 |
| 7 | -6.345 | 0.27 | air |  |
| 8 | 4.322 | 2.3 | 1.535 / 55.73 | element 4, asphere |
| 9 | -7.47 | 0.1 | air | asphere |
| 10 | -10.633 | 0.75 | 1.6379 / 23.2 | element 5, asphere |
| 11 | 4.076 | 1.52 | air | asphere |
| 12 | 3.544 | 2.24 | 1.535 / 55.73 | element 6, asphere |
| 13 | 5.587 | 0.42 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.074585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -60.192 | 7.15E-04 | -2.99484E-04 | -1.92989E-04 | 7.03614E-05 | -7.45152E-06 | 0 |
| 4 | -2.266 | -3.96894E-03 | 5.86683E-04 | -4.34962E-05 | -4.63892E-06 | 0 | 0 |
| 8 | 0 | -1.07589E-03 | -1.94981E-04 | 8.71216E-06 | -7.65643E-07 | 0 | 0 |
| 9 | 0 | -4.10167E-03 | 1.69132E-03 | -3.78877E-04 | 3.75628E-05 | -9.77655E-07 | -3.28136E-08 |
| 10 | 0 | -1.62526E-04 | 3.49337E-03 | -1.03857E-03 | 1.19072E-04 | -4.6831E-06 | 0 |
| 11 | -0.2854 | -1.40092E-03 | 4.50184E-03 | -9.54987E-04 | 6.69026E-05 | 0 | 0 |
| 12 | -4.806 | 8.91E-04 | 7.70123E-05 | 2.04118E-05 | -2.16515E-06 | 0 | 0 |
| 13 | 0 | -9.37808E-03 | 2.59187E-04 | 1.14542E-05 | 2.5892E-06 | -7.55825E-07 | 3.20686E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.021 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
