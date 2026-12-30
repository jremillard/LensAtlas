# Zoom lens, 10 elements, 6 to 34.8 mm

- lens: US8212898B2/table-6
- source: US8212898B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6 to 34.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sharp Kabushiki Kaisha from the patent "Driving method for zoom lens device, image
pickup device using the method, and mobile information device". It has 10 elements and 2 aspheric
surfaces. The focal length is 6 to 34.8 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | not given | not given | 0.615 | 12.62 | 2.527 | 4.136 |
| 2 | 34.8 | not given | not given | 12.29 | 0.945 | 5.289 | 1.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.805 | 1.024 | 1.847 / 23.8 | element 1 |
| 2 | 18.205 | 3.278 | 1.697 / 56.5 | element 2 |
| 3 | 310.629 | 0.102 | air |  |
| 4 | 15.877 | 2.356 | 1.697 / 56.5 | element 3 |
| 5 | 44.835 | d5 | air |  |
| 6 | 18.086 | 0.922 | 1.773 / 49.8 | element 4 |
| 7 | 5.747 | 2.151 | air |  |
| 8 | -8.786 | 0.922 | 1.773 / 49.8 | element 5 |
| 9 | 19.928 | 1.742 | 1.847 / 23.8 | element 6 |
| 10 | -33.548 | d10 | air |  |
| 11 | infinity | 1.024 | air | stop |
| 12 | 9.493 | 2.254 | 1.623 / 56.9 | element 7 |
| 13 | 32.689 | d13 | air | asphere |
| 14 | 10.403 | 0.922 | 1.847 / 23.8 | element 8 |
| 15 | 5.421 | 4.098 | 1.623 / 56.9 | element 9 |
| 16 | -13.543 | d16 | air | asphere |
| 17 | -5.522 | 1.024 | 1.878 / 38.1 | element 10 |
| 18 | -5.888 | 5.107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1 | 1.7233E-04 | 9.2891E-07 | 1.7204E-08 | -5.058E-10 |
| 16 | 1 | 3.5979E-04 | 9.7801E-06 | -1.0941E-06 | -1.2485E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
