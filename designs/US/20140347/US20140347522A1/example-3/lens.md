# Zoom lens, 22 elements, 14.43 to 145.4 mm, f/3.67 to 5.91

- lens: US20140347522A1/example-3
- source: US20140347522A1
- example: Example 3 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.43 to 145.4
- f_number: 3.67 to 5.91
- half_field_deg: 37.1 to 3.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom Lens and Imaging Apparatus". It has 22
elements and 4 aspheric surfaces. The focal length is 14.43 to 145.4 mm at f/3.67 to 5.91, with a
half field of 37.1 to 3.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d28 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.43 | 3.6708 | 37.102 | 1.133 | 21.7353 | 1.4374 | 12.1029 | 1.03 |
| 2 | 57.85 | 5.4085 | 10.651 | 24.2823 | 5.4909 | 6.0872 | 7.4531 | 19.1189 |
| 3 | 145.4 | 5.9148 | 3.671 | 41.7003 | 1.7 | 3.6419 | 9.8984 | 24.825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.0553 | 1.5 | 1.90366 / 31.31 | element 1 |
| 2 | 52.5697 | 0.01 | 1.56732 / 42.84 | element 2 |
| 3 | 52.5697 | 5.57 | 1.497 / 81.61 | element 3 |
| 4 | -146.2327 | 0.2 | air |  |
| 5 | 39.5728 | 3.97 | 1.618 / 63.39 | element 4 |
| 6 | 112.3407 | d6 | air |  |
| 7 | 79.0234 | 0.2 | 1.5146 / 49.96 | element 5, asphere |
| 8 | 65.0676 | 0.9 | 1.91082 / 35.25 | element 6 |
| 9 | 12.3717 | 4.1854 | air |  |
| 10 | -23.873 | 0.75 | 1.91082 / 35.25 | element 7 |
| 11 | 42.3962 | 0.493 | air |  |
| 12 | 28.5426 | 3.373 | 1.92286 / 20.88 | element 8 |
| 13 | -24.6589 | 1.015 | air |  |
| 14 | -14.8587 | 0.75 | 1.7725 / 49.62 | element 9 |
| 15 | -49.5781 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 13.2954 | 3.248 | 1.58313 / 59.46 | element 10, asphere |
| 18 | -32.0948 | 0.2 | air | asphere |
| 19 | 62.5251 | 0.62 | 1.86188 / 42.08 | element 11 |
| 20 | 15.8491 | 2.02 | air |  |
| 21 | 61.739 | 2.85 | 1.58313 / 59.46 | element 12, asphere |
| 22 | -15.2253 | 0.01 | 1.56732 / 42.84 | element 13 |
| 23 | -15.2253 | 0.6 | 1.90766 / 33.41 | element 14 |
| 24 | -25.8791 | 1.02 | air |  |
| 25 | 109.2068 | 0.58 | 1.91082 / 35.25 | element 15 |
| 26 | 20.0859 | 0.01 | 1.56732 / 42.84 | element 16 |
| 27 | 20.0859 | 3.7247 | 1.61882 / 64.32 | element 17 |
| 28 | -16.2282 | d28 | air |  |
| 29 | 51.3428 | 1.683 | 1.80518 / 25.46 | element 18 |
| 30 | -75.7267 | 0.01 | 1.56732 / 42.84 | element 19 |
| 31 | -75.7267 | 0.6 | 1.8042 / 46.5 | element 20 |
| 32 | 15.6073 | d32 | air |  |
| 33 | -18.5559 | 0.9 | 1.80518 / 25.46 | element 21 |
| 34 | -28.5021 | d34 | air |  |
| 35 | -152.2485 | 2.3543 | 1.72916 / 54.67 | element 22 |
| 36 | -38.5471 | 11 | air |  |
| 37 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 38 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.19556E-05 | -5.12224E-08 | 4.21707E-10 | 2.89639E-12 |
| 17 | 0 | -4.81203E-05 | -6.04617E-07 | 2.40398E-08 | -4.15344E-10 |
| 18 | 0 | 1.17843E-04 | -9.32847E-07 | 2.61092E-08 | -4.24829E-10 |
| 21 | 0 | -5.75515E-06 | -1.80638E-07 | 2.44731E-09 | -5.4334E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.43 | mm | 0.0577 | printed | the lens table of Example 3 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | the lens table of Example 3 |
| f_2 | focal length | position 2 | 57.85 | mm | 0.231 | printed | the lens table of Example 3 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | the lens table of Example 3 |
| f_3 | focal length | position 3 | 145.4 | mm | 0.582 | printed | the lens table of Example 3 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0727 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20140347522_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
