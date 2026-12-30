# Zoom lens, 15 elements, 7.27 to 34.94 mm, f/2.44 to 3.57

- lens: US7151637B2/lens-table-1
- source: US7151637B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.27 to 34.94
- f_number: 2.44 to 3.57
- half_field_deg: 38.19 to 8.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and a camera providing the same". It
has 15 elements and 3 aspheric surfaces. The focal length is 7.27 to 34.94 mm at f/2.44 to 3.57,
with a half field of 38.19 to 8.83 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.27 | 2.44 | 38.19 | 0.5 | 18.5 | 1.39 | 2.41 | 4.81 |
| 2 | 15.95 | 2.82 | 18.84 | 13.75 | 7.14 | 3.92 | 3.95 | 7.68 |
| 3 | 34.94 | 3.57 | 8.83 | 25.02 | 2 | 7.46 | 14.01 | 5.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.984 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 53.176 | 5.56 | 1.48749 / 70.23 | element 2 |
| 3 | 633.665 | 0.2 | air |  |
| 4 | 36.654 | 5.26 | 1.72916 / 54.68 | element 3 |
| 5 | 119.187 | d5 | air |  |
| 6 | 49.09 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 10.001 | 2.75 | air |  |
| 8 | 16.722 | 1.5 | 1.58313 / 59.46 | element 5 |
| 9 | 8.732 | 5.24 | air | asphere |
| 10 | -14.056 | 1 | 1.497 / 81.54 | element 6 |
| 11 | 50.111 | 0.2 | air |  |
| 12 | 27.235 | 2.47 | 1.84666 / 23.78 | element 7 |
| 13 | -101.004 | d13 | air |  |
| 14 | infinity | 1.05 | air | stop |
| 15 | 16.683 | 4 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 124.749 | 1.98 | air | asphere |
| 17 | -44.242 | 2.06 | 1.52249 / 59.84 | element 9 |
| 18 | -16.226 | 2.28 | air |  |
| 19 | -111.996 | 1 | 1.84666 / 23.78 | element 10 |
| 20 | 15.401 | 4.45 | 1.497 / 81.54 | element 11 |
| 21 | -15.401 | d21 | air |  |
| 22 | 37.023 | 2.44 | 1.84666 / 23.78 | element 12 |
| 23 | -37.023 | 0.4 | air |  |
| 24 | -30.255 | 1.2 | 1.801 / 34.97 | element 13 |
| 25 | 30.255 | d25 | air |  |
| 26 | 17.52 | 3.28 | 1.497 / 81.54 | element 14 |
| 27 | -101.995 | 1.77 | air |  |
| 28 | -72.328 | 1.21 | 1.71736 / 29.52 | element 15 |
| 29 | infinity | d29 | air |  |
| 30 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.92 | 1.54771 / 62.84 |  |
| 32 | infinity | 0.8 | air |  |
| 33 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 34 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -7.8184E-05 | -1.4968E-06 | 1.6607E-08 | -3.0609E-10 |
| 15 | 0 | -4.881E-06 | -1.4792E-06 | 3.2464E-08 | -5.7274E-10 |
| 16 | 0 | 1.11422E-04 | -1.38829E-06 | 2.48696E-08 | -4.72103E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27 | mm | 0.0291 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 15.95 | mm | 0.0638 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 34.94 | mm | 0.14 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
