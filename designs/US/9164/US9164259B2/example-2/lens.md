# Zoom lens, 11 elements, 18 to 56 mm, f/3.55 to 4.55

- lens: US9164259B2/example-2
- source: US9164259B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18 to 56
- f_number: 3.55 to 4.55
- half_field_deg: 38.27 to 14.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zooming optical system, imaging optical device,
and digital device". It has 11 elements and 4 aspheric surfaces. The focal length is 18 to 56 mm at
f/3.55 to 4.55, with a half field of 38.27 to 14.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18 | 3.55 | 38.27 | 0.5 | 12.985 | 2.491 | 4.415 | 0.955 | 1.001798 |
| 2 | 31.75 | 4 | 24.097 | 6.627 | 4.996 | 2.909 | 3.996 | 10.217 | 1.006282 |
| 3 | 56 | 4.55 | 14.229 | 19.439 | 1.913 | 4.905 | 2 | 18.089 | 1.008317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.371 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 27.997 | 7.469 | 1.7725 / 49.65 | element 2 |
| 3 | 208.393 | d3 | air |  |
| 4 | 98.898 | 1.2 | 1.834 / 37.35 | element 3 |
| 5 | 11.821 | 10.174 | air |  |
| 6 | -82.294 | 0.8 | 1.56384 / 60.82 | element 4 |
| 7 | 13.917 | 2.746 | 1.84666 / 23.78 | element 5 |
| 8 | 54.287 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.292 | 3.99 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -37.006 | 1.579 | air | asphere |
| 12 | -38.215 | 1.011 | 1.72342 / 37.99 | element 7 |
| 13 | 8.307 | 7.436 | 1.497 / 81.61 | element 8 |
| 14 | -14.821 | d14 | air |  |
| 15 | -49.843 | 3.518 | 1.7433 / 49.33 | element 9, asphere |
| 16 | -19.928 | d16 | air | asphere |
| 17 | -22.425 | 1 | 1.7859 / 43.93 | element 10 |
| 18 | 85.58 | d18 | air |  |
| 19 | -628.884 | 1.532 | 1.90366 / 31.31 | element 11 |
| 20 | -123.408 | 12 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.82861E-05 | -2.80618E-07 | 9.22021E-09 |
| 11 | 0 | 7.34941E-05 | -1.1092E-07 | 7.4318E-09 |
| 15 | 0 | -1.93234E-04 | -1.13457E-06 | -2.45347E-08 |
| 16 | 0 | -1.4168E-04 | -8.01688E-07 | -9.50276E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18 | mm | 0.072 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.27 deg, position 1 | 12.927 | mm | 0.259 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 31.75 | mm | 0.127 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
