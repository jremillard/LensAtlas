# Zoom lens, 7 elements, 3 to 9 mm, f/2.8 to 5.2

- lens: US7540671B2/example-6-lens-table-13
- source: US7540671B2
- example: Example 6 lens table 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 9
- f_number: 2.8 to 5.2
- half_field_deg: 46.4 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 5 aspheric surfaces. The focal length is 3 to 9 mm at
f/2.8 to 5.2, with a half field of 46.4 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 2.8 | 46.4 | 7.08 | 0.23 | 1.91 | 0.735439 |
| 2 | 5.2 | 3.7 | 25.8 | 2.79 | 4.07 | 0.9 | 0.729241 |
| 3 | 9 | 5.2 | 14.8 | 0.22 | 6.51 | 2.49 | 0.697962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.641 | 0.6 | 1.6935 / 53.21 | element 1 |
| 2 | 3.758 | 1.62 | air | asphere |
| 3 | 7.085 | 0.83 | 1.84666 / 23.78 | element 2 |
| 4 | 13.743 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.644 | 1.36 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -23.518 | 0.1 | air |  |
| 8 | 8.588 | 0.82 | 1.788 / 47.37 | element 4, asphere |
| 9 | -3.659 | 0.6 | 1.68893 / 31.07 | element 5 |
| 10 | 2.8 | d10 | air |  |
| 11 | 4.441 | 1.29 | 1.497 / 81.54 | element 6 |
| 12 | 4.321 | d12 | air | asphere |
| 13 | 5.613 | 1.2 | 1.6935 / 53.21 | element 7 |
| 14 | 556.044 | 0.22 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.73 | 1.40877E-06 | 1.25212E-04 | -9.63026E-06 | 3.57391E-07 |
| 6 | 0.181 | -3.50134E-04 | -9.65305E-05 | 1.52691E-04 | -3.81912E-05 |
| 8 | -19.376 | -1.33804E-03 | -1.00926E-03 | 0 | 0 |
| 12 | 0 | -1.98092E-04 | 1.58372E-04 | 0 | 0 |
| 14 | 0 | 4.78191E-03 | -3.69614E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 6 lens table 13 in text.md |
| f_2 | focal length | position 2 | 5.2 | mm | 0.051 | printed | lens table of Example 6 lens table 13 in text.md |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | lens table of Example 6 lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
