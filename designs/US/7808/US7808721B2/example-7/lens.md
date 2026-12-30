# Zoom lens, 7 elements, 8.1 to 23.32 mm, f/1.86 to 3.86

- lens: US7808721B2/example-7
- source: US7808721B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 23.32
- f_number: 1.86 to 3.86
- half_field_deg: 30.86 to 10.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system". It has 7 elements and 9
aspheric surfaces. The focal length is 8.1 to 23.32 mm at f/1.86 to 3.86, with a half field of 30.86
to 10.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 1.86 | 30.86 | 20.69 | 3.59 | 1.26 | 3.39 |
| 2 | 13.65 | 2.46 | 18.225 | 9.75 | 6.22 | 5.55 | 1.39 |
| 3 | 23.32 | 3.86 | 10.84 | 6.43 | 17.41 | 4.68 | 0.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.274 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 15.613 | d2 | air | asphere |
| 3 | 14.914 | 2.05 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -36.211 | 0.1 | air | asphere |
| 5 | 6.74 | 2.89 | 1.883 / 40.76 | element 3, asphere |
| 6 | 30.586 | 0.5 | 2.00069 / 25.46 | element 4 |
| 7 | 4.878 | 1.72 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8.33 | 0.8 | 1.94595 / 17.98 | element 5 |
| 10 | -14.723 | 0.18 | air |  |
| 11 | 60.339 | 2.55 | 1.883 / 40.76 | element 6, asphere |
| 12 | -11.469 | d12 | air | asphere |
| 13 | -11.106 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -7.881 | d14 | air | asphere |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.518 | 4.88141E-05 | -3.21382E-08 | 0 | 4.02767E-12 |
| 2 | -2.161 | 6.44536E-05 | -2.46896E-07 | 7.75334E-09 | 0 |
| 3 | -0.175 | -1.92171E-05 | -3.8973E-07 | -1.82966E-08 | 1.26317E-10 |
| 4 | -17.775 | -1.94577E-05 | -2.58431E-07 | -1.15784E-08 | 1.32488E-10 |
| 5 | 0.036 | -2.54431E-05 | -5.5873E-07 | -5.36386E-10 | -6.90965E-12 |
| 11 | -11.838 | -1.37364E-04 | -4.56316E-06 | -3.54608E-08 | 0 |
| 12 | -0.837 | -5.64622E-05 | -6.19494E-06 | 3.58402E-08 | -1.10103E-09 |
| 13 | -2.908 | -9.86766E-04 | 3.81895E-05 | 0 | 0 |
| 14 | 0 | 0 | 3.39609E-05 | 5.27968E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 13.65 | mm | 0.0546 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 23.32 | mm | 0.0933 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
