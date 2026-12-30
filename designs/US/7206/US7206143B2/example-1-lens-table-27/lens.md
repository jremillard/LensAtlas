# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-1-lens-table-27
- source: US7206143B2
- example: Example 1 lens table 27, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 2.8364 | 0.9028 | 1.52542 / 55.7 | element 1 |
| 3 | -8.3419 | 0.3425 | air |  |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 18.5501 | 0.5093 | air | asphere |
| 6 | -1.905 | 0.7767 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.5007 | 0.2 | air | asphere |
| 8 | 1.9964 | 0.909 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.7159 | 2.3097 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 7.1381 | 0.0040034 | -0.014903 | 0.0064131 |
| 5 | 0 | 0.0083982 | -0.0038234 | -0.0073744 |
| 6 | 0 | 0.081884 | 0.016154 | -0.011018 |
| 7 | -1.0079 | 0.011127 | 0.0096565 | 0.0011138 |
| 8 | -1.5841 | -0.043508 | 0.0048152 | -0.00021719 |
| 9 | -3.3708 | -0.031495 | 0.0023335 | -8.7619e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 1 lens table 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 6 is printed as -1.1018 x 10^-1. With it the rays at the edge of the picture scatter
  over 0.46 mm, with -1.1018 x 10^-2 over 0.002 mm, as in the other examples. The smaller value is
  entered.
- Image height in the patent: 3.17 mm.
