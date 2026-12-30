# Zoom lens, 20 elements, 71.5 to 291.996 mm, f/4.57 to 5.92

- lens: US9429738B2/example-2
- source: US9429738B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 71.5 to 291.996
- f_number: 4.57 to 5.92
- half_field_deg: 6.535 to 1.607
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus having the same".
It has 20 elements and 2 aspheric surfaces. The focal length is 71.5 to 291.996 mm at f/4.57 to
5.92, with a half field of 6.535 to 1.607 degrees. The table gives 2 positions.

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
| 1 | 71.5 | 4.57 | 6.535 | 2.5 | 41.74977 | 55.00355 |
| 2 | 291.996 | 5.92 | 1.607 | 52.27624 | 0.51657 | 105.24624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.10 |  |
| 2 | infinity | 0.084 | air |  |
| 3 | 104.1487 | 4.2338 | 1.548141 / 45.79 | element 1 |
| 4 | 3764.8349 | 0.2 | air |  |
| 5 | 92.8285 | 1.5 | 1.79504 / 28.69 | element 2 |
| 6 | 48.4504 | 4.582 | 1.696797 / 55.53 | element 3 |
| 7 | 125 | 0.2 | 1.5278 / 64.37 | element 4 |
| 8 | 125 | 0.2 | 1.5571 / 93.32 | element 5, diffractive |
| 9 | 125.0001 | d9 | air | asphere |
| 10 | 309.0696 | 1.519 | 1.59319 / 67.90 | element 6 |
| 11 | 28.6653 | 3.1912 | 1.84666 / 23.78 | element 7 |
| 12 | 46.1966 | 3.5171 | air |  |
| 13 | -51.6803 | 1.3 | 1.651 / 56.17 | element 8 |
| 14 | 169.7247 | 1.5 | 1.651 / 56.17 | element 9 |
| 15 | 162.6744 | d15 | air |  |
| 16 | infinity | 1.8 | air | stop |
| 17 | 51.0889 | 5.9661 | 1.59319 / 67.90 | element 10 |
| 18 | -40 | 1 | 1.61266 / 44.46 | element 11 |
| 19 | -119.6454 | 10 | air |  |
| 20 | 37.235 | 4.8169 | 1.49782 / 82.52 | element 12 |
| 21 | -92.99 | 1.3 | 1.8061 / 33.27 | element 13 |
| 22 | 40.8865 | 0.1 | air |  |
| 23 | 23.158 | 3.8452 | 1.548141 / 45.79 | element 14, asphere |
| 24 | 55.2954 | 0.5 | air |  |
| 25 | 33.5464 | 2.2124 | 1.84666 / 23.78 | element 15 |
| 26 | 27.671 | 2.5 | 1.49782 / 82.52 | element 16 |
| 27 | 34.622 | 4.6969 | air |  |
| 28 | 39.0433 | 4 | 1.79504 / 28.69 | element 17 |
| 29 | -47.5285 | 1.8101 | 1.804398 / 39.58 | element 18 |
| 30 | 20.6959 | 5.8812 | air |  |
| 31 | 27.301 | 3.8357 | 1.56732 / 42.70 | element 19 |
| 32 | -53.1056 | 1.5429 | air |  |
| 33 | -25.4384 | 3 | 1.696797 / 55.53 | element 20 |
| 34 | -121.6843 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.505 | -4.6934E-08 | -2.7663E-11 | 2.6292E-14 | -2.0608E-17 |
| 23 | -0.113 | -1.5158E-06 | -2.4883E-10 | 7.1991E-13 | 2.5938E-16 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 8 | -1.4345e-05 | -6.4843e-10 | 2.5512e-12 | -6.7302e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 291.996 | mm | 1.17 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.00355 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 105.24624 | mm | 0.03 | printed | lens table of Example 2 in text.md |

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
