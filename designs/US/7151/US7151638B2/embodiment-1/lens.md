# Zoom lens, 9 elements, 4.74 to 21.591 mm, f/3.32 to 4.98

- lens: US7151638B2/embodiment-1
- source: US7151638B2
- example: Tables 1, 1A and 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.74 to 21.591
- f_number: 3.32 to 4.98
- half_field_deg: 39.14 to 9.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming lens system and device using the zooming
lens system". It has 9 elements and 5 aspheric surfaces. The focal length is 4.74 to 21.591 mm at
f/3.32 to 4.98, with a half field of 39.14 to 9.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d4 | d9 | d10 | d15 | d17 | d19 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.74 | 0.6 | 7.051 | 3.043 | 2 | 3.484 | 0.800389 | 3.32 | 39.14 |
| 2 | 10.131 | 6.655 | 4.217 | 1.054 | 7.725 | 2.583 | 0.7996344 | not given | not given |
| 3 | 21.591 | 15.68 | 1.2 | 1 | 10.995 | 2.382 | 0.8004232 | 4.98 | 9.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.33 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 15.002 | 0.26 | air |  |
| 3 | 15.442 | 3.47 | 1.7725 / 49.6 | element 2 |
| 4 | 135.649 | d4 | air |  |
| 5 | 91.446 | 0.84 | 1.83481 / 42.7 | element 3, asphere |
| 6 | 4.439 | 1.77 | air |  |
| 7 | 15.704 | 2.67 | 1.74077 / 27.8 | element 4 |
| 8 | -6.205 | 0.74 | 1.83481 / 42.7 | element 5 |
| 9 | 632.018 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 8.333 | 2.78 | 1.58913 / 61.15 | element 6, asphere |
| 12 | -8.607 | 0.1 | air | asphere |
| 13 | 15.588 | 2.42 | 1.83481 / 42.7 | element 7 |
| 14 | -4.691 | 0.8 | 1.69895 / 30.1 | element 8 |
| 15 | 4.498 | d15 | air |  |
| 16 | 12.5 | 2.21 | 1.5434 / 56 | element 9, asphere |
| 17 | -34.711 | d17 | air |  |
| 18 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.424E-04 | -2.92208E-06 | 9.4021E-09 | -4.16456E-11 |
| 9 | 0 | -5.16761E-04 | 1.81605E-06 | -1.01642E-06 | -1.75699E-08 |
| 11 | 0 | -1.08496E-03 | -2.17192E-05 | 5.79037E-06 | -5.25493E-07 |
| 12 | 0 | 4.85474E-04 | -4.4946E-05 | 8.98429E-06 | -5.68154E-07 |
| 16 | 0 | -5.46424E-05 | 1.80637E-05 | -9.17793E-07 | 2.09899E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.74 | mm | 0.019 | printed | Tables 1, 1A and 2 in text.md |
| f_2 | focal length | position 2 | 10.131 | mm | 0.0405 | printed | Tables 1, 1A and 2 in text.md |
| f_3 | focal length | position 3 | 21.591 | mm | 0.0864 | printed | Tables 1, 1A and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
