# Zoom lens, 16 elements, 9.3 to 29.1 mm, f/1.8 to 2.6

- lens: US10409043B2/example-3
- source: US10409043B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.3 to 29.1
- f_number: 1.8 to 2.6
- half_field_deg: 42.15 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus and method for manufacturing variable magnification optical system". It has 16 elements
and 7 aspheric surfaces. The focal length is 9.3 to 29.1 mm at f/1.8 to 2.6, with a half field of
42.15 to 15.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d13 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.3 | 1.8 | 42.15 | 1 | 19.2 | 1.6 | 5.2 | 9.8 |
| 2 | 19 | 2.3 | 22.65 | 13.9 | 4.9 | 1.6 | 5.2 | 17.2 |
| 3 | 29.1 | 2.6 | 15.35 | 23.9 | 1.2 | 1.6 | 10.08 | 17.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.371 | 1.6 | 1.94595 / 17.98 | element 1 |
| 2 | 32.926 | 6.9 | 1.795 / 45.31 | element 2 |
| 3 | 140.257 | d3 | air |  |
| 4 | 175.52 | 1.5 | 1.8208 / 42.65 | element 3, asphere |
| 5 | 10.809 | 7.48 | air | asphere |
| 6 | -15.455 | 0.92 | 2.001 / 29.14 | element 4 |
| 7 | -20.858 | 0.28 | air |  |
| 8 | -101.287 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | 38.949 | 0 | air |  |
| 10 | 36.831 | 4.78 | 1.84666 / 23.78 | element 6 |
| 11 | -25.842 | 0.94 | air |  |
| 12 | -14.557 | 0.92 | 1.80139 / 45.46 | element 7 |
| 13 | -25.88 | d13 | air | asphere |
| 14 | infinity | 1.2 | air | stop |
| 15 | 18.69 | 3.57 | 1.497103 / 81.56 | element 8, asphere |
| 16 | -63.173 | 0.78 | air | asphere |
| 17 | 42.863 | 3.79 | 1.80809 / 22.74 | element 9 |
| 18 | -17.82 | 1 | 1.79504 / 28.69 | element 10 |
| 19 | 28.455 | 2.21 | air |  |
| 20 | -54.464 | 0.9 | 1.80809 / 22.74 | element 11 |
| 21 | 34.705 | 4.33 | 1.49782 / 82.57 | element 12 |
| 22 | -16.135 | 0.5 | air |  |
| 23 | 21.394 | 0.8 | 2.001 / 29.14 | element 13 |
| 24 | 17.003 | 3.74 | 1.55332 / 71.67 | element 14 |
| 25 | -60.926 | d25 | air | asphere |
| 26 | 29.947 | 0.8 | 1.4971 / 81.49 | element 15 |
| 27 | 14.925 | d27 | air | asphere |
| 28 | 29.674 | 1.9 | 1.49782 / 82.57 | element 16 |
| 29 | 96 | d29 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 31 | infinity | 1.11 | air |  |
| 32 | infinity | 1.59 | 1.5168 / 63.88 |  |
| 33 | infinity | 0.3 | air |  |
| 34 | infinity | 0.7 | 1.5168 / 63.88 |  |
| 35 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.79E-05 | -4.38E-07 | 3.57E-09 | -1.72E-11 | 3.66E-14 |
| 5 | 0 | 3.02E-05 | -1.77E-07 | 2.51E-09 | 2.36E-11 | 0 |
| 13 | 0 | -1.03E-05 | -1.42E-07 | 2E-09 | -1.18E-11 | 0 |
| 15 | 0 | 1.6E-05 | 1.53E-08 | 4.77E-09 | 0 | 0 |
| 16 | 0 | 9.01E-05 | 4.44E-09 | 5.55E-09 | 0 | 0 |
| 25 | 0 | 2.01E-05 | -2.52E-07 | 4.9E-09 | -3.5E-11 | 0 |
| 27 | 0 | -1.52E-05 | 2.25E-07 | -5.15E-09 | 4.7E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.3 | mm | 0.0372 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.611 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 3, 13, 27, 29 of the patent change with the focal length, and those after
  25 and 27 with the object distance. The patent also prints D25 and D27 for a near object (2.52,
  4.05, 5.19 and 4.38, 2.75, 6.49), but not how far away it is, so only infinity is given here. Most
  spaces are printed to 0.1 mm, so the focal length of position 3 comes out as 28.6 mm.
