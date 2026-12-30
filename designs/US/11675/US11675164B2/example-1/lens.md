# Wide-angle lens, 7 elements, 3.533 mm

- lens: US11675164B2/example-1
- source: US11675164B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.533
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by MAXELL, LTD. from the patent "Imaging lens system and imaging device". It has 7
elements and 2 aspheric surfaces. The focal length is 3.533 mm, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.575 | 1 | 1.7725 / 49.5 | element 1 |
| 2 | 2.304 | 2.952 | air |  |
| 3 | 4.486 | 1.671 | 1.72916 / 54.7 | element 2 |
| 4 | 5.636 | 1.653 | air |  |
| 5 | 55.769 | 1.524 | 1.82115 / 24.1 | element 3 |
| 6 | -6.78 | -0.198 | air |  |
| 7 | infinity | 0.506 | air | stop |
| 8 | 4.791 | 1.911 | 1.4971 / 81.6 | element 4 |
| 9 | -6.565 | 0.8 | 1.94595 / 18 | element 5 |
| 10 | 12.632 | 1.077 | air |  |
| 11 | 5.478 | 2.223 | 1.58313 / 59.5 | element 6 |
| 12 | -3.385 | 0.706 | air |  |
| 13 | -17.785 | 0.907 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 3.514 | 0.6 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 13 | -2.7316 | -3.9946E-03 | -3.1571E-03 | 1.1736E-04 | 3.5875E-05 | 1.3417E-05 | -1.9196E-06 |
| 14 | -1.2005 | -4.3852E-03 | 1.3618E-03 | 1.9355E-04 | -2.7316E-04 | 5.4196E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.533 | mm | 0.0141 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
