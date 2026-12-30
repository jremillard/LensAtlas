# Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.66 to 5

- lens: US7339749B2/example-7
- source: US7339749B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.59
- f_number: 2.66 to 5
- half_field_deg: 30.383 to 10.838
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 5 aspheric surfaces. The focal length is 6.45 to
18.59 mm at f/2.66 to 5, with a half field of 30.38 to 10.84 degrees. The table gives 3 positions.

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
| 1 | 6.45 | 2.66 | 30.383 | 13.7 | 5.6 | 1.9 |
| 2 | 11 | 3.53 | 17.966 | 6.34 | 10.43 | 1.6 |
| 3 | 18.59 | 5 | 10.838 | 2.1 | 18.08 | 1.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.142 | 0.9 | 1.83481 / 42.71 | element 1 |
| 2 | 6.466 | 2.05 | air |  |
| 3 | 23.852 | 2.25 | 1.84666 / 23.78 | element 2, asphere |
| 4 | -115.636 | d4 | air | asphere |
| 5 | infinity | 0.52 | air | stop |
| 6 | 9.836 | 2.1 | 1.58913 / 61.14 | element 3, asphere |
| 7 | -14.876 | 0.1 | air | asphere |
| 8 | 4.7 | 2.01 | 1.60311 / 60.64 | element 4 |
| 9 | 7.84 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | 3.321 | d10 | air |  |
| 11 | -234.912 | 2.23 | 1.52542 / 55.78 | element 6 |
| 12 | -9.384 | d12 | air | asphere |
| 13 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 4.986 | -1.57553E-04 | -2.56359E-06 | -2.06881E-07 | -1.96672E-09 | 0 |
| 4 | 0 | -3.80671E-04 | -3.3562E-07 | -7.60214E-07 | 2.91748E-08 | -6.16124E-10 |
| 6 | 2.683 | -7.48363E-04 | -3.47002E-05 | -1.28246E-06 | 0 | 0 |
| 7 | 5.711 | 1.876E-04 | -3.25799E-05 | -5.16557E-08 | 0 | 0 |
| 12 | 0 | 6.90315E-04 | -3.12977E-05 | 1.51283E-06 | -3.12539E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
