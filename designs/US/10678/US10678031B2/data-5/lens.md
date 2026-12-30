# Zoom lens, 13 elements, 3.92 to 155.08 mm, f/1.65 to 4.93

- lens: US10678031B2/data-5
- source: US10678031B2
- example: Numerical Data 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.92 to 155.08
- f_number: 1.65 to 4.93
- half_field_deg: 39.24 to 1.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
the zoom lens, and image pickup system including the zoom lens". It has 13 elements and 4 aspheric
surfaces. The focal length is 3.92 to 155.08 mm at f/1.65 to 4.93, with a half field of 39.24 to
1.18 degrees. The table gives 3 positions.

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
| 1 | 3.92 | 1.65 | 39.24 | 0.59 | 33.08 | 6.07 | 3.86 | 2.59 |
| 2 | 41.78 | 3 | 4.38 | 26.99 | 6.69 | 0.74 | 9.09 | 2.7 |
| 3 | 155.08 | 4.93 | 1.18 | 32.78 | 0.89 | 0.7 | 1.98 | 9.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.43 | 1.35 | 1.85478 / 24.8 | element 1 |
| 2 | 30.048 | 7.15 | 1.62299 / 58.2 | element 2, diffractive |
| 3 | 312.657 | 0.15 | air | |
| 4 | 33.303 | 3.28 | 1.6968 / 55.5 | element 3 |
| 5 | 95.941 | d5 | air | |
| 6 | 90.907 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 7.616 | 3.55 | air | |
| 8 | 43.227 | 0.6 | 1.76385 / 48.5 | element 5 |
| 9 | 13.074 | 2.7 | air | |
| 10 | -23.176 | 0.6 | 1.6968 / 55.5 | element 6 |
| 11 | 39.227 | 0.1 | air | |
| 12 | 18.96 | 1.92 | 1.92286 / 18.9 | element 7 |
| 13 | -371.553 | d13 | air | |
| 14 | infinity | d14 | air | stop |
| 15 | 10.558 | 5.05 | 1.497 / 81.5 | element 8, asphere |
| 16 | -57.427 | 6.1 | air | asphere |
| 17 | 60.983 | 0.6 | 1.95375 / 32.3 | element 9 |
| 18 | 9.452 | 2.47 | 1.497 / 81.5 | element 10 |
| 19 | 116.223 | 0.38 | air | |
| 20 | 8.06 | 2.83 | 1.497 / 81.5 | element 11, asphere |
| 21 | -31.288 | d21 | air | asphere |
| 22 | -60.844 | 0.4 | 1.8515 / 40.8 | element 12 |
| 23 | 8.477 | d23 | air | |
| 24 | 18.199 | 1.97 | 1.91082 / 35.3 | element 13 |
| 25 | -22.005 | 2.49 | air | |
| 26 | infinity | 1.75 | 1.51633 / 64.1 | |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.66800E+00 | 1.08233E-04 | -2.32732E-07 | 3.89330E-09 | -2.28046E-11 |
| 16 | 0 | 2.37556E-05 | 1.67969E-08 | 0 | 0 |
| 20 | 0 | -1.85236E-04 | -1.31069E-06 | -8.89070E-08 | 1.06936E-09 |
| 21 | 0 | 1.78207E-04 | -1.32686E-06 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -1.10388E-04 | 6.25615E-08 | -6.95772E-11 | 1.48193E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.92 | mm | 0.0157 | printed | lens table of Numerical Data 5 in text.md |
| f_2 | focal length | position 2 | 41.78 | mm | 0.167 | printed | lens table of Numerical Data 5 in text.md |
| f_3 | focal length | position 3 | 155.08 | mm | 0.62 | printed | lens table of Numerical Data 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed focal lengths `f_1`, `f_2` and `f_3` need the diffractive surface. With it they come
  out as 3.92, 41.76, 154.43 mm. A calculation that leaves it out gives 3.90, 40.10, 118.33 mm.
