# Miniature camera lens, 6 elements, 5.24 mm

- lens: US10131278B2/example-1
- source: US10131278B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera,
vehicle-mounted camera, sensing device, and vehicle-mounted sensing device". It has 6 elements and 8
aspheric surfaces. The focal length is 5.24 mm, with a half field of 34 degrees.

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
| 1 | 9.464 | 0.84 | 1.51633 / 64.14 | element 1 |
| 2 | 3.265 | 0.73 | air |  |
| 3 | 11.502 | 1.61 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 8.15 | 0.22 | air | asphere |
| 5 | infinity | 0.38 | air | stop |
| 6 | 52.755 | 4 | 1.804 / 46.58 | element 3 |
| 7 | -6.185 | 0.35 | air |  |
| 8 | 4.335 | 2.26 | 1.535 / 55.73 | element 4, asphere |
| 9 | -8.488 | 0.1 | air | asphere |
| 10 | -14.146 | 0.75 | 1.6379 / 23.2 | element 5, asphere |
| 11 | 3.967 | 1.55 | air | asphere |
| 12 | 3.549 | 2.21 | 1.535 / 55.73 | element 6, asphere |
| 13 | 5.456 | 0.42 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.074705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -71.662 | 8.84557E-04 | -3.54166E-04 | -1.73349E-04 | 6.81025E-05 | -7.45152E-06 | 0 |
| 4 | -2.1284 | -3.69081E-03 | 5.21514E-04 | -3.09299E-05 | -5.83639E-06 | 0 | 0 |
| 8 | 0 | -1.3444E-03 | -1.88343E-04 | 5.65682E-06 | -5.79769E-07 | 0 | 0 |
| 9 | 0 | -4.56724E-03 | 1.66839E-03 | -3.7775E-04 | 3.77902E-05 | -1.00912E-06 | -3.42926E-08 |
| 10 | 0 | -2.05415E-04 | 3.50834E-03 | -1.03903E-03 | 1.18593E-04 | -4.71453E-06 | 0 |
| 11 | -0.2362 | -1.30444E-03 | 4.5834E-03 | -9.6687E-04 | 6.61906E-05 | 0 | 0 |
| 12 | -4.7629 | 7.71668E-04 | 6.53451E-05 | 2.21692E-05 | -2.18355E-06 | 0 | 0 |
| 13 | 0 | -9.30528E-03 | 2.27081E-04 | 9.16248E-06 | 2.88449E-06 | -7.4193E-07 | 3.07218E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
