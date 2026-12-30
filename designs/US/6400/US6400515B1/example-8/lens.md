# Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.15 to 2.88

- lens: US6400515B1/example-8
- source: US6400515B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.5
- f_number: 2.15 to 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 11 elements and 5 aspheric
surfaces. The focal length is 5.1 to 29.5 mm at f/2.15 to 2.88. The table gives 3 positions.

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
| 1 | 5.1 | 2.15 | not given | 0.909 | 9.83 | 3.919 | 1.095 | 2.733857 |
| 2 | 12 | 2.46 | not given | 9.146 | 4.621 | 1.936 | 3.078 | 2.745304 |
| 3 | 29.5 | 2.88 | not given | 15.048 | 0.5 | 0.2 | 4.814 | 2.755585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.042 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 27.54 | 3.848 | 1.48749 / 70.44 | element 2 |
| 3 | -125.425 | 0.1 | air |  |
| 4 | 19.606 | 2.663 | 1.7545 / 51.57 | element 3 |
| 5 | 44.341 | d5 | air |  |
| 6 | -125.878 | 1.2 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 8.661 | 5.379 | air | asphere |
| 8 | -6.344 | 0.743 | 1.7725 / 49.77 | element 5 |
| 9 | 170.925 | 1.109 | 1.8335 / 21 | element 6 |
| 10 | -13.808 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 6.833 | 1.797 | 1.8491 / 33.85 | element 7 |
| 13 | 19.895 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 7.569 | d14 | air | asphere |
| 15 | 8.28 | 3.123 | 1.7545 / 51.57 | element 9 |
| 16 | -24.676 | 0.1 | air |  |
| 17 | 68.278 | 1.2 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 6.577 | 0.1 | air | asphere |
| 19 | 6.36 | 5.645 | 1.57545 / 56.48 | element 11 |
| 20 | -56.054 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.566E-04 | -4.8752E-06 | 3.2922E-08 | 0 |
| 7 | 0 | 1.7663E-04 | 4.6973E-06 | -3.3901E-07 | 0 |
| 14 | 0 | 4.4879E-04 | 1.4888E-05 | -8.5281E-07 | 5.7505E-08 |
| 17 | 0 | 6.2336E-05 | -2.468E-05 | 4.3821E-07 | 0 |
| 18 | 0 | 7.0776E-04 | -2.0433E-05 | 8.023E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as 125.425 and taken as -125.425. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
