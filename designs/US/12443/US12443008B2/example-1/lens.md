# Projection lens, 8 elements, 11.061 mm, f/2.011

- lens: US12443008B2/example-1
- source: US12443008B2
- example: Example 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.061
- f_number: 2.011
- half_field_deg: 43.478
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Projection system and projector". It
has 8 elements and 4 aspheric surfaces. The focal length is 11.061 mm at f/2.011, with a half
field of 43.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1063 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.478 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.6 | 3.412 | 1.5365 / 56 | element 1, asphere |
| 2 | 33.26 | 4.94 | air | asphere |
| 3 | 62.59 | 1.5 | 1.4875 / 70.2 | element 2 |
| 4 | 18.74 | 19.922 | air | |
| 5 | 42.22 | 3.09 | 1.834 / 37.2 | element 3 |
| 6 | -46.68 | 0.50041 | air | |
| 7 | infinity | 12.19 | air | stop |
| 8 | -307.14 | 1 | 1.5955 / 39.2 | element 4 |
| 9 | 15.05 | 8 | 1.497 / 81.5 | element 5 |
| 10 | -12.26 | 1.2 | 1.7552 / 27.5 | element 6 |
| 11 | -49.05 | 0.2 | air | |
| 12 | -59.52 | 2.385 | 1.4875 / 70.2 | element 7 |
| 13 | -39.24 | 0.2 | air | |
| 14 | 40.24 | 6.461 | 1.5365 / 56 | element 8, asphere |
| 15 | -20.04 | 0.20019 | air | asphere |
| 16 | infinity | 23.925 | 1.5168 / 64.2 | |
| 17 | infinity | 5.00318 | air | |
| 18 | infinity | -0.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.09448E+00 | -8.78634E-04 | 1.00159E-03 | -1.05886E-04 | 3.06988E-06 | 1.55509E-07 | -3.86698E-09 | -4.95579E-10 |
| 2 | -1.00000E+02 | -1.20376E-03 | 1.70343E-03 | -2.43171E-04 | 1.62609E-05 | 2.28363E-07 | -7.88741E-08 | -2.09364E-09 |
| 14 | 0 | 0 | -2.18999E-05 | 0 | 7.03290E-08 | 0 | -1.49424E-10 | 0 |
| 15 | 0 | 0 | 2.39426E-05 | 0 | 2.26359E-08 | 0 | 7.38394E-11 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -6.53534E-12 | 5.54636E-13 | 6.91541E-14 | 4.16933E-15 | -1.51364E-16 | -1.32836E-17 | -5.29770E-19 |
| 2 | 2.87495E-10 | 2.78596E-11 | 1.83829E-12 | -1.77922E-13 | -2.96733E-14 | -2.32779E-16 | 6.11188E-17 |
| 14 | -4.06354E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | -7.55428E-13 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 8.92389E-21 | -1.68839E-21 | 4.58578E-22 | -1.46956E-23 |
| 2 | 2.46593E-17 | -5.88329E-19 | -1.39215E-19 | 6.13128E-21 |
| 14 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.061 | mm | 0.0442 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 29.125 | mm | 0.117 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
