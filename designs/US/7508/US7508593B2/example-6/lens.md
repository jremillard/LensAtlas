# Zoom lens, 14 elements, 6.44 to 62.54 mm, f/3.57 to 5.05

- lens: US7508593B2/example-6
- source: US7508593B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 62.54
- f_number: 3.57 to 5.05
- half_field_deg: 30.265 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 14 elements
and 7 aspheric surfaces. The focal length is 6.44 to 62.54 mm at f/3.57 to 5.05. The table gives 3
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
| 1 | 6.44 | 3.57 | 30.265 | 0.7 | 14.46 | 15.68 | 4.91 | 11.3 |
| 2 | 20.14 | 4.35 | 9.885 | 8.73 | 6.42 | 6.9 | 12.91 | 12.01 |
| 3 | 62.54 | 5.05 | 3.27 | 14.66 | 0.5 | 0.5 | 28.34 | 3.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.341 | 1.25 | 1.92286 / 20.88 | element 1 |
| 2 | 30.656 | 1.58 | air |  |
| 3 | infinity | 20 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 114.433 | 3.17 | 1.6968 / 55.53 | element 2 |
| 6 | -38.49 | 0.2 | air |  |
| 7 | 23.076 | 3.92 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -295.72 | d8 | air | asphere |
| 9 | -62.81 | 1 | 1.8061 / 40.92 | element 4, asphere |
| 10 | 10.054 | 1.37 | air | asphere |
| 11 | 23.42 | 0.81 | 1.834 / 37.16 | element 5 |
| 12 | 10.758 | 2.02 | 1.92286 / 20.88 | element 6 |
| 13 | 21.953 | d13 | air |  |
| 14 | 20.606 | 1.96 | 1.92286 / 20.88 | element 7 |
| 15 | -500.211 | 0.5 | air |  |
| 16 | infinity | 2.14 | air | stop |
| 17 | -17.992 | 0.85 | 1.834 / 37.16 | element 8 |
| 18 | 128.562 | d18 | air |  |
| 19 | 11.483 | 3.92 | 1.497 / 81.54 | element 9, asphere |
| 20 | -15.733 | 0.2 | air | asphere |
| 21 | 30.25 | 2.2 | 1.497 / 81.54 | element 10 |
| 22 | -39.295 | 0.2 | air |  |
| 23 | 218.999 | 2.91 | 1.6968 / 55.53 | element 11 |
| 24 | -10.277 | 0.7 | 1.801 / 34.97 | element 12 |
| 25 | 15.308 | d25 | air |  |
| 26 | -13.028 | 0.65 | 1.834 / 37.16 | element 13 |
| 27 | 39.859 | 4.02 | 1.58313 / 59.46 | element 14 |
| 28 | -8.547 | d28 | air | asphere |
| 29 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.38966E-06 | -1.91366E-07 | 4.81848E-10 | -9.54519E-13 |
| 8 | 0 | 2.29347E-06 | -2.49275E-07 | 1.26189E-09 | -2.67086E-12 |
| 9 | 0 | 3.46412E-04 | -1.06969E-05 | 1.68348E-07 | -9.59194E-10 |
| 10 | 0 | 2.31436E-04 | -1.10427E-05 | 1.34542E-07 | -5.20044E-10 |
| 19 | -0.03 | -1.22877E-04 | 2.60859E-06 | -1.37347E-07 | 3.38239E-09 |
| 20 | 0 | 1.14647E-04 | 3.26236E-06 | -1.82366E-07 | 4.37908E-09 |
| 28 | 0 | 2.41744E-04 | 5.4282E-07 | 6.7985E-08 | -1.94165E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 20.14 | mm | 0.0806 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 62.54 | mm | 0.25 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
