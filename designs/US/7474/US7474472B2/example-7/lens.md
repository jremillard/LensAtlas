# Zoom lens, 7 elements, 7.86 to 22.52 mm, f/1.86 to 3.04

- lens: US7474472B2/example-7
- source: US7474472B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.86 to 22.52
- f_number: 1.86 to 3.04
- half_field_deg: 31.62 to 11.335
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 7 aspheric surfaces. The focal length is 7.86 to 22.52 mm at f/1.86 to
3.04, with a half field of 31.62 to 11.335 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.86 | 1.86 | 31.62 | 21.8 | 6.3 | 1.64 |
| 2 | 12.38 | 2.18 | 19.995 | 9.68 | 7.92 | 3.31 |
| 3 | 22.52 | 3.04 | 11.335 | 1.69 | 17.36 | 4.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.732 | 0.9 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 14.601 | 1.8 | 1.83918 / 23.85 | element 2 |
| 3 | 27.894 | d3 | air | asphere |
| 4 | 12.843 | 2.2 | 1.7432 / 49.34 | element 3, asphere |
| 5 | -99.138 | 0.8 | air | asphere |
| 6 | infinity | 0.2 | air | stop |
| 7 | 7.183 | 2.15 | 1.883 / 40.76 | element 4 |
| 8 | 29.767 | 0.5 | 1.8081 / 22.76 | element 5 |
| 9 | 5.037 | d9 | air |  |
| 10 | 10.779 | 2.57 | 1.6935 / 53.21 | element 6, asphere |
| 11 | 42.476 | d11 | air | asphere |
| 12 | 40 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 13 | 30.242 | 1 | air |  |
| 14 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.70392E-04 | -2.36418E-06 | 1.14962E-08 | 3.13033E-10 | -5.19506E-12 | 2.48049E-14 |
| 3 | 0 | 1.33513E-04 | -1.87741E-06 | 1.49663E-08 | 3.63709E-11 | 0 | 0 |
| 4 | 0.597 | -1.74298E-04 | -1.34175E-06 | -8.12069E-08 | -2.96234E-09 | 0 | 0 |
| 5 | 0 | -7.7674E-05 | -8.1852E-07 | -1.51793E-07 | -4.25649E-10 | 0 | 0 |
| 10 | 0 | -3.34112E-04 | 1.72489E-06 | -1.12625E-07 | 0 | 0 | 0 |
| 11 | 0 | -6.82941E-04 | 3.40824E-06 | -5.60943E-08 | 0 | 0 | 0 |
| 12 | 0 | -1.84764E-03 | 5.24923E-05 | -3.73324E-06 | 1.00779E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.86 | mm | 0.0314 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.38 | mm | 0.0495 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 22.52 | mm | 0.0901 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A8 of surface 3 as -1.49663E-08. With 1.49663e-08 the image of a point is 1.6 um
  wide per mm of focal length in place of 20, so the printed number is a misprint. The table has the
  corrected number.
