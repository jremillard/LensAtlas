# Zoom lens, 13 elements, 3.77 to 242.4 mm, f/1.65 to 6.5

- lens: US10678031B2/data-6
- source: US10678031B2
- example: Numerical Data 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.77 to 242.4
- f_number: 1.65 to 6.5
- half_field_deg: 40.31 to 0.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
the zoom lens, and image pickup system including the zoom lens". It has 13 elements and 4 aspheric
surfaces. The focal length is 3.77 to 242.4 mm at f/1.65 to 6.5, with a half field of 40.31 to 0.76
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.77 | 1.65 | 40.31 | 0.6 | 50.78 | 9.35 | 4.32 | 2.09 |
| 2 | 51.81 | 3 | 3.53 | 41.5 | 9.88 | 1.45 | 10.71 | 3.6 |
| 3 | 242.4 | 6.5 | 0.76 | 50.48 | 0.9 | 0.7 | 1.97 | 13.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.351 | 2 | 1.85478 / 24.8 | element 1 |
| 2 | 43.541 | 8.92 | 1.62299 / 58.2 | element 2, diffractive |
| 3 | 1332.553 | 0.15 | air | |
| 4 | 43.706 | 3.93 | 1.60311 / 60.6 | element 3 |
| 5 | 103.689 | d5 | air | |
| 6 | 85.46 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.503 | 4.33 | air | |
| 8 | 78.594 | 0.6 | 1.76385 / 48.5 | element 5 |
| 9 | 20.075 | 2.88 | air | |
| 10 | -25.065 | 0.6 | 1.60311 / 60.6 | element 6 |
| 11 | 42.578 | 0.1 | air | |
| 12 | 24.418 | 2.19 | 1.95906 / 17.5 | element 7 |
| 13 | -317.091 | d13 | air | |
| 14 | infinity | d14 | air | stop |
| 15 | 10.776 | 5.85 | 1.497 / 81.5 | element 8, asphere |
| 16 | -53.713 | 4.92 | air | asphere |
| 17 | 37.985 | 2.2 | 1.437 / 95.1 | element 9 |
| 18 | -24.436 | 0.6 | 1.95375 / 32.3 | element 10 |
| 19 | 19.813 | 2.56 | air | |
| 20 | 8.232 | 2.81 | 1.497 / 81.5 | element 11, asphere |
| 21 | -28.478 | d21 | air | asphere |
| 22 | -45.764 | 0.4 | 1.8515 / 40.8 | element 12 |
| 23 | 8.849 | d23 | air | |
| 24 | 16.665 | 2.16 | 1.91082 / 35.3 | element 13 |
| 25 | -22.683 | 2.48 | air | |
| 26 | infinity | 1.75 | 1.51633 / 64.1 | |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.32628E+00 | 7.80039E-05 | 1.42926E-07 | -8.50572E-11 | 1.30037E-11 |
| 16 | 0 | 2.04044E-05 | 8.58515E-08 | 0 | 0 |
| 20 | 0 | -1.95337E-04 | -1.56355E-06 | 5.75894E-08 | -1.48501E-09 |
| 21 | 0 | 2.34513E-04 | 7.89634E-07 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -7.65163E-05 | 2.62734E-08 | -2.37848E-11 | 1.48193E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.77 | mm | 0.0151 | printed | lens table of Numerical Data 6 in text.md |
| f_2 | focal length | position 2 | 51.81 | mm | 0.207 | printed | lens table of Numerical Data 6 in text.md |
| f_3 | focal length | position 3 | 242.4 | mm | 0.97 | printed | lens table of Numerical Data 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed focal lengths `f_1`, `f_2` and `f_3` need the diffractive surface. With it they come
  out as 3.77, 51.80, 243.32 mm. A calculation that leaves it out gives 3.76, 49.46, 150.26 mm.
