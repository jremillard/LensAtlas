# Zoom lens, 20 elements, 72.5 to 292 mm, f/4.57 to 5.92

- lens: US9429738B2/example-1
- source: US9429738B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 72.5 to 292
- f_number: 4.57 to 5.92
- half_field_deg: 6.445 to 1.607
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus having the same".
It has 20 elements and 2 aspheric surfaces. The focal length is 72.5 to 292 mm at f/4.57 to 5.92,
with a half field of 6.445 to 1.607 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 | d34 |
|---|---|---|---|---|---|---|
| 1 | 72.5 | 4.57 | 6.445 | 3.5 | 43.43817 | 46.73878 |
| 2 | 292 | 5.92 | 1.607 | 48.34113 | 1.5 | 108.35886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.10 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | 162.3021 | 4.128 | 1.531717 / 48.87 | element 1 |
| 4 | -338.8649 | 0.2 | air |  |
| 5 | 60.6463 | 1.9473 | 1.79504 / 28.69 | element 2 |
| 6 | 39.5506 | 5.2126 | 1.60738 / 56.75 | element 3 |
| 7 | 76.6326 | 0.2 | 1.5278 / 64.37 | element 4 |
| 8 | 76.6326 | 0.2 | 1.5571 / 93.32 | element 5, diffractive |
| 9 | 76.6327 | d9 | air | asphere |
| 10 | 1971.1306 | 1.5 | 1.59319 / 67.90 | element 6 |
| 11 | 31.1213 | 3.5 | 1.84666 / 23.78 | element 7 |
| 12 | 49.744 | 3.9343 | air |  |
| 13 | -50.6124 | 1.4 | 1.63854 / 55.48 | element 8 |
| 14 | 377.739 | 1.8271 | 1.72 / 43.68 | element 9 |
| 15 | 433.3623 | d15 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 45.1408 | 6.5901 | 1.59319 / 67.90 | element 10 |
| 18 | -66.8046 | 1.5 | 1.61266 / 44.46 | element 11 |
| 19 | -119.4217 | 11.7923 | air |  |
| 20 | 46.3036 | 5.6432 | 1.49782 / 82.52 | element 12 |
| 21 | -39.4507 | 1.4 | 1.8061 / 33.27 | element 13 |
| 22 | 43.2135 | 0.1 | air |  |
| 23 | 24.3525 | 4.399 | 1.548141 / 45.79 | element 14, asphere |
| 24 | 103.2618 | 0.5 | air |  |
| 25 | 50.0781 | 2.226 | 1.740769 / 27.78 | element 15 |
| 26 | 35.3167 | 2.5 | 1.49782 / 82.52 | element 16 |
| 27 | 51.5671 | 3.5 | air |  |
| 28 | 69.8085 | 3.6512 | 1.79504 / 28.69 | element 17 |
| 29 | -72.4518 | 2.5 | 1.651597 / 58.54 | element 18 |
| 30 | 30.7143 | 11.8372 | air |  |
| 31 | 38.3881 | 4 | 1.61266 / 44.46 | element 19 |
| 32 | -89.2924 | 2.4352 | air |  |
| 33 | -26.7709 | 1.4 | 1.59319 / 67.90 | element 20 |
| 34 | -406.7806 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.2909 | 1.6828E-08 | -6.0959E-11 | 9.6518E-14 | -4.5966E-17 |
| 23 | -0.1789 | -2.5247E-06 | -1.6008E-09 | 2.6705E-12 | -9.1305E-15 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 8 | -1.5415E-05 | 3.9619E-10 | 1.0787E-11 | -2.7463E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 292 | mm | 1.17 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.73878 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 108.35886 | mm | 0.03 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f_2`,
  `bf_1`, `bf_2`.
