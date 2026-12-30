# Zoom lens, 17 elements, 72.1 to 242 mm, f/4.1

- lens: US10877241B2/data-6
- source: US10877241B2
- example: Numerical Data 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 242
- f_number: 4.1
- half_field_deg: 16.7 to 5.11
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 3 aspheric surfaces. The focal length is 72.1 to 242 mm at f/4.1, with a half
field of 16.7 to 5.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.1 | 16.7 | 3.46 | 12.51 | 8.42 | 8.4 | 16.43 | 15.76 | 12.929542 |
| 2 | 131.78 | 4.1 | 9.32 | 32.63 | 5.48 | 10.23 | 2.93 | 11.25 | 19.04 | 25.539416 |
| 3 | 242 | 4.1 | 5.11 | 67.15 | 2.18 | 11.7 | 1.19 | 0.99 | 21.77 | 36.647022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.09 | 7.09 | 1.497 / 81.5 | element 1 |
| 2 | 648.938 | 0.2 | air | |
| 3 | 96.342 | 2.3 | 1.6134 / 44.3 | element 2 |
| 4 | 48.182 | 0.1 | air | |
| 5 | 48.446 | 9.55 | 1.43875 / 94.7 | element 3 |
| 6 | 396.637 | d6 | air | |
| 7 | 7278.577 | 1.1 | 1.59522 / 67.7 | element 4 |
| 8 | 51.556 | 3.17 | air | |
| 9 | -67.171 | 1.1 | 1.76385 / 48.5 | element 5 |
| 10 | 45.239 | 3.44 | 1.85478 / 24.8 | element 6 |
| 11 | 586.447 | d11 | air | |
| 12 | infinity | 0.5 | air | stop |
| 13 | 38.811 | 6.38 | 1.497 / 81.5 | element 7, asphere |
| 14 | -92.638 | d14 | air | |
| 15 | -37.886 | 1.2 | 1.66235 / 33 | element 8 |
| 16 | 106.371 | 2.67 | 1.84666 / 23.8 | element 9 |
| 17 | -151.985 | d17 | air | |
| 18 | 155.546 | 3.15 | 1.51742 / 52.4 | element 10 |
| 19 | -64.875 | 0.15 | air | |
| 20 | 779.19 | 1.2 | 2.0509 / 26.9 | element 11 |
| 21 | 35.606 | 5.26 | 1.51742 / 52.4 | element 12 |
| 22 | -87.387 | 0.15 | air | |
| 23 | 63.73 | 3.28 | 1.51742 / 52.4 | element 13 |
| 24 | -290.872 | 0.15 | air | |
| 25 | 41.742 | 4.4 | 1.51742 / 52.4 | element 14 |
| 26 | -419.385 | d26 | air | |
| 27 | 154.181 | 1 | 1.59282 / 68.6 | element 15 |
| 28 | 23.949 | d28 | air | |
| 29 | -81.913 | 3.19 | 1.85478 / 24.8 | element 16 |
| 30 | -38.811 | 6.77 | air | |
| 31 | -20.043 | 1.8 | 1.58313 / 59.4 | element 17, asphere |
| 32 | -54.835 | d32 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.82386E-06 | 5.45386E-10 | 2.61241E-13 | 0 |
| 31 | -6.85718E-01 | 1.18463E-05 | -4.36599E-08 | 1.96981E-10 | -3.56383E-13 |
| 32 | 0 | 4.87876E-06 | -3.64063E-08 | 1.22101E-10 | -1.89877E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Numerical Data 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.95 | mm | 0.0518 | printed | lens table of Numerical Data 6 in text.md |
| f_2 | focal length | position 2 | 131.78 | mm | 0.527 | printed | lens table of Numerical Data 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.54 | mm | 0.102 | printed | lens table of Numerical Data 6 in text.md |
| f_3 | focal length | position 3 | 242 | mm | 0.968 | printed | lens table of Numerical Data 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.63 | mm | 0.147 | printed | lens table of Numerical Data 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
