# Zoom lens, 15 elements, 5.86 to 152.27 mm, f/2.06 to 4.3

- lens: US10678031B2/data-3
- source: US10678031B2
- example: Numerical Data 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.86 to 152.27
- f_number: 2.06 to 4.3
- half_field_deg: 43.5 to 2.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
the zoom lens, and image pickup system including the zoom lens". It has 15 elements and 6 aspheric
surfaces. The focal length is 5.86 to 152.27 mm at f/2.06 to 4.3, with a half field of 43.5 to 2.05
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.86 | 2.06 | 43.5 | 0.89 | 21.19 | 17.65 | 3.19 | 8.69 |
| 2 | 29.97 | 3.7 | 10.2 | 24.05 | 1.79 | 10.4 | 10.95 | 5.65 |
| 3 | 152.27 | 4.3 | 2.05 | 38.98 | 0.8 | 0.6 | 2 | 13.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.602 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 40.415 | 5.75 | 1.59522 / 67.7 | element 2, diffractive |
| 3 | 10804.335 | 0.15 | air | |
| 4 | 39.064 | 3.69 | 1.7725 / 49.6 | element 3 |
| 5 | 106.867 | d5 | air | |
| 6 | 178.012 | 0.65 | 2.001 / 29.1 | element 4 |
| 7 | 9.122 | 3.59 | air | |
| 8 | -32.588 | 0.8 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 256.508 | 0.89 | air | asphere |
| 10 | -24.18 | 0.5 | 1.7725 / 49.6 | element 6 |
| 11 | 41.725 | 0.27 | air | |
| 12 | 25.647 | 2.07 | 1.95906 / 17.5 | element 7 |
| 13 | -48.769 | d13 | air | |
| 14 | infinity | d14 | air | stop |
| 15 | 15.618 | 2.13 | 1.88202 / 37.2 | element 8, asphere |
| 16 | 30.764 | 0.36 | air | asphere |
| 17 | 17.831 | 2.2 | 1.48749 / 70.2 | element 9 |
| 18 | 95.246 | 1.46 | air | |
| 19 | 12.595 | 1.75 | 1.497 / 81.5 | element 10 |
| 20 | 24.374 | 0.5 | 2.00069 / 25.5 | element 11 |
| 21 | 9.079 | 0.5 | air | |
| 22 | 9.807 | 3.69 | 1.497 / 81.5 | element 12, asphere |
| 23 | -25.497 | d23 | air | asphere |
| 24 | 83.715 | 0.45 | 1.883 / 40.8 | element 13 |
| 25 | 9.362 | 1 | 1.89286 / 20.4 | element 14 |
| 26 | 11.586 | d26 | air | |
| 27 | 12.019 | 4.42 | 1.497 / 81.5 | element 15 |
| 28 | -45.752 | 2.2 | air | |
| 29 | infinity | 2 | 1.51633 / 64.1 | |
| 30 | infinity | 1.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 1.35569E+01 | 1.59876E-05 | 0 | 0 | 0 |
| 9 | 2.01446E+00 | -1.85010E-05 | 0 | 0 | 0 |
| 15 | 3.28120E-01 | 2.24614E-05 | 0 | 0 | 0 |
| 16 | -1.20517E+00 | 7.48060E-05 | 0 | 0 | 0 |
| 22 | 6.77110E-01 | -9.70170E-05 | -8.09418E-07 | -2.96278E-08 | 0 |
| 23 | -3.85767E+01 | -1.74290E-04 | 8.18809E-06 | -1.80674E-07 | 2.44688E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.14561E-04 | 2.27130E-08 | -1.40452E-12 | -6.27990E-14 | 1.29981E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.86 | mm | 0.0234 | printed | lens table of Numerical Data 3 in text.md |
| f_2 | focal length | position 2 | 29.97 | mm | 0.12 | printed | lens table of Numerical Data 3 in text.md |
| f_3 | focal length | position 3 | 152.27 | mm | 0.609 | printed | lens table of Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed focal lengths `f_1`, `f_2` and `f_3` need the diffractive surface. With it they come
  out as 5.86, 29.98, 152.25 mm. A calculation that leaves it out gives 5.83, 29.40, 136.01 mm.
