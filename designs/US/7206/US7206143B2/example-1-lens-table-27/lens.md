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
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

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
- Field: not given in the lens table.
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
| 9 | 1.7159 | 2.3097 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 7.1381 | 4.0034E-03 | -1.4903E-02 | 6.4131E-03 |
| 5 | 0 | 8.3982E-03 | -3.8234E-03 | -7.3744E-03 |
| 6 | 0 | 8.1884E-02 | 1.6154E-02 | -1.1018E-01 |
| 7 | -1.0079 | 1.1127E-02 | 9.6565E-03 | 1.1138E-03 |
| 8 | -1.5841 | -4.3508E-02 | 4.8152E-03 | -2.1719E-04 |
| 9 | -3.3708 | -3.1495E-02 | 2.3335E-03 | -8.7619E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 1 lens table 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
