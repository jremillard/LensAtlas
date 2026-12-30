# Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77

- lens: US8218245B2/example-4
- source: US8218245B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 14.28 to 147.00
- f_number: 3.64 to 5.77
- half_field_deg: 39.28 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 16 elements and 4 aspheric
surfaces. The focal length is 14.28 to 147.00 mm at f/3.64 to 5.77, with a half field of 39.28 to
4.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.64 | 39.28 | 1.00 | 2.03 | 19.91 | 10.31 | 0.65 |
| 2 | 25.23 | 4.27 | 23.34 | 13.52 | 2.03 | 11.30 | 6.18 | 12.20 |
| 3 | 45.93 | 5.29 | 13.37 | 24.91 | 2.03 | 5.87 | 2.84 | 29.34 |
| 4 | 83.01 | 5.53 | 7.495 | 45.69 | 2.03 | 3.32 | 1.84 | 36.37 |
| 5 | 147.00 | 5.77 | 4.27 | 58.58 | 2.03 | 0.14 | 1.20 | 43.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.806 | 2.1 | 1.85026 / 32.27 | element 1 |
| 2 | 55.537 | 0.22 | air |  |
| 3 | 55.183 | 6.59 | 1.497 / 81.54 | element 2 |
| 4 | 2593.257 | 0.2 | air |  |
| 5 | 58.191 | 4.6 | 1.497 / 81.54 | element 3 |
| 6 | 265.264 | d6 | air |  |
| 7 | 87.495 | 0.08 | 1.5194 / 51.94 | element 4, asphere |
| 8 | 55.711 | 1.4 | 1.883 / 40.76 | element 5 |
| 9 | 13.219 | 6.88 | air |  |
| 10 | -26.006 | 1 | 1.60311 / 60.64 | element 6 |
| 11 | 47.99 | 0.2 | air |  |
| 12 | 39.321 | 3.94 | 1.68893 / 31.07 | element 7 |
| 13 | -25.47 | d13 | air |  |
| 14 | -17.538 | 1 | 1.6968 / 55.53 | element 8 |
| 15 | 20.538 | 3.3 | 1.801 / 34.97 | element 9 |
| 16 | -177.108 | d16 | air |  |
| 17 | infinity | 2.51 | air | stop |
| 18 | 29.528 | 3.3 | 1.497 / 81.54 | element 10 |
| 19 | -53.401 | 0.2 | air |  |
| 20 | 26.783 | 4.9 | 1.58267 / 46.42 | element 11 |
| 21 | -21.738 | 1 | 1.8061 / 40.92 | element 12 |
| 22 | 30.903 | d22 | air |  |
| 23 | 16.415 | 4.1 | 1.497 / 81.54 | element 13, asphere |
| 24 | 946.366 | 0.2 | air | asphere |
| 25 | 63.794 | 2.2 | 1.51633 / 64.14 | element 14 |
| 26 | -106.816 | 0.37 | air |  |
| 27 | -215.224 | 1 | 1.79952 / 42.22 | element 15 |
| 28 | 17.756 | 4.45 | 1.51633 / 64.14 | element 16 |
| 29 | -82.977 | d29 | air | asphere |
| 30 | infinity | 4.57 | 1.51633 / 64.14 |  |
| 31 | infinity | 31.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -57.339 | 3.31527E-05 | -9.83234E-08 | 2.94267E-10 | -4.3304E-13 |
| 23 | -0.07 | -1.59829E-05 | -1.03495E-07 | -9.05368E-10 | 8.87364E-12 |
| 24 | -18595.299 | -3.05742E-05 | -4.23559E-07 | 2.62174E-09 | 5.67797E-13 |
| 29 | -101.899 | 5.71762E-05 | 7.60246E-07 | -3.41864E-09 | 9.322E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | Numeric Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.02 | mm | 0.02 | printed | Numeric Example 4 in text.md |
| f_2 | focal length | position 2 | 25.23 | mm | 0.101 | printed | Numeric Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.02 | mm | 0.0276 | printed | Numeric Example 4 in text.md |
| f_3 | focal length | position 3 | 45.93 | mm | 0.184 | printed | Numeric Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.02 | mm | 0.0376 | printed | Numeric Example 4 in text.md |
| f_4 | focal length | position 4 | 83.01 | mm | 0.332 | printed | Numeric Example 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 31.02 | mm | 0.02 | printed | Numeric Example 4 in text.md |
| f_5 | focal length | position 5 | 147.00 | mm | 0.588 | printed | Numeric Example 4 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 31.02 | mm | 0.0406 | printed | Numeric Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space behind surface 16 is wrong at positions 2 to 5: 12.51, 7.22, 4.81, 1.76. The
  values here come from the printed total length and back focus. With them all five focal lengths
  and the image distance agree with the print; with the printed ones the focal length is up to 30 %
  off.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
