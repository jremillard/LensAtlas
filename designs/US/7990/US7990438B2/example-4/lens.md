# Zoom lens, 6 elements, 7.53 to 21.64 mm, f/2.88 to 4.85

- lens: US7990438B2/example-4
- source: US7990438B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.53 to 21.64
- f_number: 2.88 to 4.85
- half_field_deg: 35.63 to 12.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Imaging apparatus adapted to implement
electrical image restoration processing". It has 6 elements and 4 aspheric surfaces. The focal
length is 7.53 to 21.64 mm at f/2.88 to 4.85. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.53 | 2.88 | 35.63 | 14.53 | 4.2 | 3.59 |
| 2 | 13.03 | 3.65 | 20.06 | 5.73 | 4.8 | 6.48 |
| 3 | 21.64 | 4.85 | 12.08 | 0.93 | 5.98 | 11.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -161.991 | 0.9 | 1.80495 / 40.82 | element 1 |
| 2 | 6.913 | 0.99 | air | asphere |
| 3 | 8.642 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 16.041 | d4 | air |  |
| 5 | infinity | -0.63 | air | stop |
| 6 | 4.954 | 1.96 | 1.8058 / 40.7 | element 3, asphere |
| 7 | 1516.267 | 1.23 | 1.84666 / 23.78 | element 4 |
| 8 | 5.425 | 1.82 | 1.58233 / 59.3 | element 5 |
| 9 | 9.657 | d9 | air | asphere |
| 10 | 7.546 | 1.53 | 1.53113 / 55.8 | element 6, asphere |
| 11 | 10.842 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.87 | 1.41073E-03 | -2.69982E-05 | 5.40138E-07 | -3.54775E-09 |
| 6 | -4.078 | 4.18707E-03 | -1.93051E-04 | 1.49474E-05 | -5.15576E-07 |
| 9 | 0.544 | 3.86999E-03 | 4.32859E-05 | 4.91914E-05 | 1.74369E-07 |
| 10 | 0 | -1.91072E-04 | 2.67762E-05 | -2.37736E-06 | 9.64213E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.53 | mm | 0.0301 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.03 | mm | 0.0521 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.64 | mm | 0.0866 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
