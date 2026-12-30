# Zoom lens, 9 elements, 6.42 to 44.85 mm, f/3.5 to 4.86

- lens: US7508593B2/example-2
- source: US7508593B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 44.85
- f_number: 3.5 to 4.86
- half_field_deg: 30.36 to 4.515
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 9 elements and
5 aspheric surfaces. The focal length is 6.42 to 44.85 mm at f/3.5 to 4.86. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.42 | 3.5 | 30.36 | 0.7 | 11.15 | 17.82 | 3.99 | 7.59 |
| 2 | 17.8 | 3.99 | 11.145 | 7.51 | 4.33 | 8.47 | 13.46 | 7.45 |
| 3 | 44.85 | 4.86 | 4.515 | 11.35 | 0.5 | 0.5 | 25.94 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 252.674 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 25.849 | 1.55 | air |  |
| 3 | infinity | 13.8 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.961 | 2.85 | 1.77377 / 47.17 | element 2 |
| 6 | -36.901 | d6 | air | asphere |
| 7 | -24.023 | 1 | 1.8061 / 40.92 | element 3 |
| 8 | 6.787 | 1.9 | air | asphere |
| 9 | 17.424 | 1.45 | 1.92286 / 20.88 | element 4 |
| 10 | 48.482 | d10 | air |  |
| 11 | 21.867 | 1.43 | 1.92286 / 20.88 | element 5 |
| 12 | 44.453 | 0.62 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.026 | 4.33 | 1.497 / 81.54 | element 6, asphere |
| 15 | -17.674 | 0.2 | air | asphere |
| 16 | 32.791 | 3.06 | 1.618 / 63.33 | element 7 |
| 17 | -10.025 | 0.7 | 1.64769 / 33.79 | element 8 |
| 18 | 6.7 | d18 | air |  |
| 19 | 19.385 | 2.24 | 1.497 / 81.54 | element 9 |
| 20 | -28.616 | d20 | air | asphere |
| 21 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.34741E-05 | 1.1764E-08 | -3.40284E-09 | 4.01722E-11 |
| 8 | 0 | -5.9354E-04 | -1.73598E-06 | -1.41556E-08 | -7.24531E-09 |
| 14 | 0 | -2.0371E-04 | -1.29966E-06 | 1.80688E-08 | -1.05297E-09 |
| 15 | 0 | 2.12348E-04 | -1.24892E-06 | 5.4075E-08 | -1.11623E-09 |
| 20 | 0 | 5.40754E-05 | 1.86019E-06 | -1.47162E-07 | 2.77271E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.8 | mm | 0.0712 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.85 | mm | 0.179 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
