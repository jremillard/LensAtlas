# Zoom lens, 14 elements, 6.45 to 57.45 mm, f/3.51 to 5.04

- lens: US7508593B2/example-5
- source: US7508593B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 57.45
- f_number: 3.51 to 5.04
- half_field_deg: 30.275 to 3.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 14 elements
and 5 aspheric surfaces. The focal length is 6.45 to 57.45 mm at f/3.51 to 5.04. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.51 | 30.275 | 0.6 | 13.07 | 16.5 | 4.32 | 10.25 |
| 2 | 19.11 | 4.15 | 10.405 | 8.12 | 5.55 | 8.46 | 12.1 | 10.46 |
| 3 | 57.45 | 5.04 | 3.53 | 13.17 | 0.5 | 0.5 | 27.56 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.504 | 1.25 | 1.92286 / 20.88 | element 1 |
| 2 | 30.816 | 1.48 | air |  |
| 3 | infinity | 18.6 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 54.499 | 2.69 | 1.6968 / 55.53 | element 2 |
| 6 | -54.049 | 0.2 | air |  |
| 7 | 24.259 | 3.28 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -139.447 | d8 | air |  |
| 9 | -463.526 | 1 | 1.8061 / 40.92 | element 4 |
| 10 | 9.037 | 1.06 | air | asphere |
| 11 | 20.143 | 0.73 | 1.801 / 34.97 | element 5 |
| 12 | 9.919 | 1.77 | 1.92286 / 20.88 | element 6 |
| 13 | 17.476 | d13 | air |  |
| 14 | 18.014 | 1.89 | 1.92286 / 20.88 | element 7 |
| 15 | -501.29 | 0.35 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | -20.502 | 0.7 | 1.834 / 37.16 | element 8 |
| 18 | 49.343 | d18 | air |  |
| 19 | 12.878 | 3.51 | 1.497 / 81.54 | element 9, asphere |
| 20 | -19.845 | 0.2 | air | asphere |
| 21 | 17.564 | 2.49 | 1.497 / 81.54 | element 10 |
| 22 | -52.664 | 0.3 | air |  |
| 23 | 111.813 | 2.79 | 1.6968 / 55.53 | element 11 |
| 24 | -10.822 | 0.69 | 1.801 / 34.97 | element 12 |
| 25 | 13.249 | d25 | air |  |
| 26 | -48.171 | 0.64 | 1.834 / 37.16 | element 13 |
| 27 | 16.798 | 2.8 | 1.59201 / 67.02 | element 14 |
| 28 | -12.997 | d28 | air | asphere |
| 29 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -9.97436E-06 | -3.26566E-08 | 3.5939E-10 | -1.94315E-12 |
| 10 | 0 | -1.61569E-04 | -1.78122E-06 | 5.42952E-08 | -1.38762E-09 |
| 19 | 0 | -9.00996E-05 | 1.78316E-06 | -8.86379E-08 | 2.07955E-09 |
| 20 | 0 | 6.38849E-05 | 1.78689E-06 | -1.0175E-07 | 2.43499E-09 |
| 28 | 0 | 1.75335E-04 | 1.15134E-06 | 1.95726E-08 | -2.0564E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 19.11 | mm | 0.0764 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 57.45 | mm | 0.23 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
