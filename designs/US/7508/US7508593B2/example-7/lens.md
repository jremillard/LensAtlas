# Zoom lens, 14 elements, 6.4 to 62.59 mm, f/3.51 to 5

- lens: US7508593B2/example-7
- source: US7508593B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 62.59
- f_number: 3.51 to 5
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 14 elements
and 5 aspheric surfaces. The focal length is 6.4 to 62.59 mm at f/3.51 to 5, with a half field of 5
degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.4 | 3.51 | 5 | 0.7 | 13.38 | 15.45 | 4.71 | 11.3 |
| 2 | 20.08 | 4.21 | not given | 8.32 | 5.75 | 7.06 | 11.81 | 12.53 |
| 3 | 62.59 | 5 | not given | 13.58 | 0.5 | 0.5 | 27.9 | 3.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.069 | 1.25 | 1.92286 / 20.88 | element 1 |
| 2 | 28.798 | 1.67 | air |  |
| 3 | infinity | 20 | 2.0033 / 28.27 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 142.78 | 2.99 | 1.6968 / 55.53 | element 2 |
| 6 | -38.246 | 0.2 | air |  |
| 7 | 20.625 | 3.98 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -330.679 | d8 | air |  |
| 9 | -84.749 | 1 | 1.8061 / 40.92 | element 4 |
| 10 | 8.103 | 1.29 | air | asphere |
| 11 | 21.123 | 0.75 | 1.883 / 40.76 | element 5 |
| 12 | 10.413 | 2.06 | 1.92286 / 20.88 | element 6 |
| 13 | 25.612 | d13 | air |  |
| 14 | 25.148 | 1.73 | 1.92286 / 20.88 | element 7 |
| 15 | -277.094 | 0.51 | air |  |
| 16 | infinity | 2.39 | air | stop |
| 17 | -17.097 | 0.8 | 1.834 / 37.16 | element 8 |
| 18 | -350.515 | d18 | air |  |
| 19 | 12.3 | 3.98 | 1.497 / 81.54 | element 9, asphere |
| 20 | -19.049 | 0.2 | air | asphere |
| 21 | 30.391 | 2.43 | 1.497 / 81.54 | element 10 |
| 22 | -29.542 | 0.2 | air |  |
| 23 | 53.684 | 3.14 | 1.6968 / 55.53 | element 11 |
| 24 | -10.68 | 0.7 | 1.834 / 37.16 | element 12 |
| 25 | 15.94 | d25 | air |  |
| 26 | -15.689 | 0.65 | 1.834 / 37.16 | element 13 |
| 27 | 19.707 | 5.06 | 1.58313 / 59.46 | element 14 |
| 28 | -9.604 | d28 | air | asphere |
| 29 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.003 | -8.22508E-06 | -1.37269E-08 | 9.63885E-12 | -2.31603E-13 |
| 10 | 0.003 | -2.6655E-04 | -1.83735E-06 | -6.13298E-09 | -4.95749E-10 |
| 19 | 0.003 | -1.0214E-04 | 1.6215E-06 | -6.60157E-08 | 1.35535E-09 |
| 20 | 0 | 9.05331E-05 | 1.77154E-06 | -7.96448E-08 | 1.6453E-09 |
| 28 | 0 | 1.93468E-04 | 1.24115E-06 | -2.20183E-08 | 2.20113E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 20.08 | mm | 0.0803 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 62.59 | mm | 0.25 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
