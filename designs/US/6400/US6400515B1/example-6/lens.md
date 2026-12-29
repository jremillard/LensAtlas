# Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.04 to 2.88

- lens: US6400515B1/example-6
- source: US6400515B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.5
- f_number: 2.04 to 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 11 elements and 5 aspheric
surfaces. The focal length is 5.1 to 29.5 mm at f/2.04 to 2.88. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.04 | not given | 0.5 | 12.321 | 4.868 | 1 | 2.798848 |
| 2 | 12 | 2.34 | not given | 7.378 | 5.443 | 2.651 | 3.217 | 2.808763 |
| 3 | 29.5 | 2.88 | not given | 12.321 | 0.5 | 0.2 | 5.668 | 2.812597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.282 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 24.393 | 3.953 | 1.71402 / 53.04 | element 2 |
| 3 | 906.24 | 0.1 | air |  |
| 4 | 19.593 | 2.514 | 1.82317 / 42.49 | element 3 |
| 5 | 46.718 | d5 | air |  |
| 6 | 299.608 | 1.2 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 8.414 | 5.893 | air | asphere |
| 8 | -7.59 | 0.857 | 1.7725 / 49.77 | element 5 |
| 9 | 38.99 | 1.278 | 1.8335 / 21 | element 6 |
| 10 | -18.635 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 7.684 | 2.101 | 1.84902 / 33.39 | element 7 |
| 13 | 30.947 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 8.532 | d14 | air | asphere |
| 15 | 7.957 | 3.139 | 1.78283 / 47.19 | element 9 |
| 16 | -25.917 | 0.1 | air |  |
| 17 | 525.29 | 1.2 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 6.887 | 0.1 | air | asphere |
| 19 | 6.336 | 5.568 | 1.5103 / 56.67 | element 11 |
| 20 | -68.59 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.1709E-04 | -1.8329E-06 | 1.0898E-08 | 0 |
| 7 | 0 | 1.0916E-04 | 2.9366E-06 | -5.5087E-08 | 0 |
| 14 | 0 | 3.0221E-04 | 9.4148E-06 | -4.609E-07 | 2.239E-08 |
| 17 | 0 | 1.9557E-04 | -2.6628E-05 | 4.2985E-07 | 0 |
| 18 | 0 | 9.6285E-04 | -1.8887E-05 | 8.4935E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
