# Zoom lens, 12 elements, 18.5 to 53.5 mm, f/3.57 to 5.85

- lens: US10466454B2/table-4
- source: US10466454B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.57 to 5.85
- half_field_deg: 39.49 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, imaging device and method for
manufacturing the zoom optical system". It has 12 elements and 2 aspheric surfaces. The focal length
is 18.5 to 53.5 mm at f/3.57 to 5.85, with a half field of 39.49 to 14.36 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.568 | 39.495 | 1 | 14.194 | 1.346 | 17.386065 |
| 2 | 34.061 | 4.7 | 21.888 | 12.968 | 5.413 | 1.617 | 27.445539 |
| 3 | 53.5 | 5.851 | 14.364 | 22.438 | 1 | 2.481 | 37.949518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.912 | 1.5 | 1.83481 / 42.73 | element 1 |
| 2 | 44.077 | 4.405 | 1.59319 / 67.9 | element 2 |
| 3 | -288.5 | d3 | air |  |
| 4 | 33.454 | 1.2 | 1.83481 / 42.73 | element 3, asphere |
| 5 | 10.199 | 4.749 | air |  |
| 6 | -36.627 | 1 | 1.71999 / 50.27 | element 4 |
| 7 | 36.778 | 0.404 | air |  |
| 8 | 19.164 | 2.419 | 1.84666 / 23.8 | element 5 |
| 9 | 95.617 | d9 | air |  |
| 10 | 89.31 | 1.766 | 1.603 / 65.44 | element 6 |
| 11 | -30.641 | 3.342 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 9.587 | 3.001 | 1.61272 / 58.54 | element 7 |
| 14 | -1767.044 | 1 | 1.84666 / 23.8 | element 8 |
| 15 | 20.932 | 2.301 | air |  |
| 16 | 151.332 | 1.699 | 1.49782 / 82.57 | element 9 |
| 17 | 24.318 | 1.805 | air |  |
| 18 | 16.814 | 3.077 | 1.5186 / 69.89 | element 10 |
| 19 | -24.653 | 1.282 | air |  |
| 20 | -12.479 | 1 | 1.90265 / 35.72 | element 11, asphere |
| 21 | 194.68 | d21 | air |  |
| 22 | 41.253 | 2.502 | 1.84666 / 23.8 | element 12 |
| 23 | -90.972 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.31511E-05 | -1.12654E-07 | 7.35232E-10 | -2.69203E-12 |
| 20 | 0 | -1.69994E-04 | -2.07858E-06 | 6.76235E-09 | -8.84176E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.38 | mm | 0.0695 | printed | lens table of Table 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.495 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 34.061 | mm | 0.136 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.437 | mm | 0.11 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.937 | mm | 0.152 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
