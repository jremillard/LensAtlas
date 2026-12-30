# Zoom lens, 7 elements, 6.6 to 31 mm, f/3.27 to 6.03

- lens: US7576927B2/example-1
- source: US7576927B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31
- f_number: 3.27 to 6.03
- half_field_deg: 31.33 to 6.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 31 mm
at f/3.27 to 6.03, with a half field of 31.33 to 6.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.27 | 31.33 | 1.09 | 12.72 | 2.03 | 4.88 |
| 2 | 14.15 | 3.95 | 14.695 | 7.2 | 5.6 | 5.1 | 6.2 |
| 3 | 31 | 6.03 | 6.89 | 13.17 | 1.16 | 12.7 | 5.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.934 | 3.07 | 1.497 / 81.54 | element 1, asphere |
| 2 | -42.835 | d2 | air | asphere |
| 3 | -19.839 | 1.01 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 5.567 | 1.4 | air | asphere |
| 5 | 9.356 | 1.99 | 1.92286 / 20.88 | element 3 |
| 6 | 24.062 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 5.751 | 2.32 | 1.66895 / 42.79 | element 4, asphere |
| 9 | -15.27 | 0.16 | air | asphere |
| 10 | 13.075 | 1.68 | 1.72916 / 54.68 | element 5 |
| 11 | -12.975 | 0.73 | 1.84666 / 23.78 | element 6 |
| 12 | 4.161 | d12 | air |  |
| 13 | 14.113 | 2.3 | 1.84666 / 23.78 | element 7 |
| 14 | -213.721 | d14 | air |  |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.31307E-05 | 4.47328E-07 | -1.42154E-08 | 7.92701E-11 |
| 2 | 0 | -3.66261E-05 | 1.09806E-06 | -3.13291E-08 | 2.69041E-10 |
| 3 | 0 | 2.62138E-04 | 4.61213E-06 | -2.80283E-07 | 2.5009E-09 |
| 4 | 0 | -3.66221E-04 | 1.28582E-05 | -1.97532E-07 | -5.10749E-08 |
| 8 | 0.519 | -1.09678E-03 | -1.22542E-05 | -3.95552E-06 | 2.30119E-07 |
| 9 | 0 | 1.94217E-04 | 7.31289E-06 | -3.40421E-06 | 3.05416E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A4 of surface 2 as 3.66261E-05. With -3.66261e-05 the image of a point is 1.6 um
  wide per mm of focal length in place of 12, so the printed number is a misprint. The table has the
  corrected number.
