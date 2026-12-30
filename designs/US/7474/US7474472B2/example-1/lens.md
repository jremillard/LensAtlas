# Zoom lens, 7 elements, 7.98 to 22.98 mm, f/1.84 to 3.45

- lens: US7474472B2/example-1
- source: US7474472B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.98 to 22.98
- f_number: 1.84 to 3.45
- half_field_deg: 31.005 to 10.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 7.98 to 22.98 mm at f/1.84 to
3.45. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 7.98 | 1.84 | 31.005 | 17.81 | 6.49 | 2.51 |
| 2 | 12.38 | 2.3 | 19.56 | 9.15 | 11.36 | 1.87 |
| 3 | 22.98 | 3.45 | 10.57 | 1.3 | 21.21 | 1.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.591 | 0.85 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 11.203 | 1.99 | air | asphere |
| 3 | 22.665 | 2.4 | 2.0033 / 28.27 | element 2 |
| 4 | -1878.73 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 8.37 | 2.8 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -38.98 | 0.1 | air | asphere |
| 8 | 9.076 | 2.4 | 1.883 / 40.76 | element 4 |
| 9 | 159.652 | 0.5 | 1.76182 / 26.52 | element 5 |
| 10 | 4.77 | d10 | air |  |
| 11 | 163.107 | 2.3 | 1.52542 / 55.78 | element 6 |
| 12 | -13.302 | d12 | air | asphere |
| 13 | 47.335 | 0.8 | 1.52542 / 55.78 | element 7, asphere |
| 14 | 157.532 | 0.5 | air |  |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.857 | 1.9117E-05 | -7.9399E-07 | 1.25291E-08 | -2.06253E-09 | 1.96883E-11 |
| 2 | -0.331 | -4.8301E-05 | -1.87391E-06 | 9.14916E-08 | -2.06253E-09 | 1.96883E-11 |
| 6 | -0.325 | -1.08286E-04 | 5.17066E-07 | -7.59167E-08 | 3.18869E-09 | 0 |
| 7 | -18.058 | 7.08103E-05 | 5.33584E-07 | -6.05038E-08 | 3.22384E-09 | 0 |
| 12 | 0 | 2.25205E-04 | 1.09111E-05 | -1.45088E-06 | 2.99941E-08 | 0 |
| 13 | 0 | -3.95988E-04 | 5.73474E-05 | -4.14057E-06 | 6.74351E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.98 | mm | 0.0319 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.38 | mm | 0.0495 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22.98 | mm | 0.0919 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
