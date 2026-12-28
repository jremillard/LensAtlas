# Zoom lens, 18 elements, 18.5 to 195 mm, f/3.58 to 5.89

- lens: US20100220400A1/example-4
- source: US20100220400A1
- example: Example 4 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 195
- f_number: 3.58 to 5.89
- half_field_deg: 39.89 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "ZOOM LENS, OPTICAL APPARATUS EQUIPPED THEREWITH
AND METHOD FOR MANUFACTURING THE ZOOM LENS". It has 18 elements and 4 aspheric surfaces. The focal
length is 18.5 to 195 mm at f/3.58 to 5.89, with a half field of 39.89 to 4.22 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.58 | 39.89 | 2.07 | 29.4 | 7.5 | 38 |
| 2 | 70.24 | 5.11 | 11.44 | 38 | 11 | 2 | 67.28 |
| 3 | 195 | 5.89 | 4.22 | 60 | 1.8 | 0.4 | 80.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.6264 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 64.5215 | 8.8 | 1.497 / 81.61 | element 2 |
| 3 | -502.5306 | 0.1 | air |  |
| 4 | 60.4775 | 6.3 | 1.603 / 65.47 | element 3 |
| 5 | 295.9384 | d5 | air |  |
| 6 | 757.8898 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 150 | 1.2 | 1.816 / 46.63 | element 5 |
| 8 | 14.7418 | 6.5 | air |  |
| 9 | -37.4285 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 855.9338 | 0.1 | air |  |
| 11 | 36.4002 | 4.8 | 1.84666 / 23.78 | element 7 |
| 12 | -38.2802 | 0.9 | air |  |
| 13 | -25.9865 | 1 | 1.788 / 47.38 | element 8 |
| 14 | 250.1396 | d14 | air | asphere |
| 15 | infinity | 0.5 | air | stop |
| 16 | 39.9769 | 3 | 1.603 / 65.47 | element 9 |
| 17 | -39.9769 | 0.1 | air |  |
| 18 | 27.0291 | 3.6 | 1.497 / 81.61 | element 10 |
| 19 | -30.9025 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | 15022.6378 | 3 | air |  |
| 21 | -47.6472 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -54.8674 | 1 | 1.7725 / 49.61 | element 13 |
| 23 | 28.9153 | 1.8 | 1.80518 / 25.43 | element 14 |
| 24 | 77.8261 | 2.6 | air |  |
| 25 | infinity | d25 | air |  |
| 26 | 74.7506 | 4.4 | 1.676974 / 54.52 | element 15, asphere |
| 27 | -32.8683 | 0.6 | air |  |
| 28 | 113.7229 | 4 | 1.48749 / 70.24 | element 16 |
| 29 | -31.3823 | 1.4 | 1.834 / 37.17 | element 17 |
| 30 | 57.5744 | 1.5 | air |  |
| 31 | -127.9425 | 3.3 | 1.5168 / 64.12 | element 18 |
| 32 | -27.8519 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.85064E-05 | -5.88122E-08 | 1.30157E-10 | -1.19816E-13 |
| 14 | 0 | 6.90787E-07 | -1.55867E-08 | -1.21063E-10 | 7.0736E-13 |
| 21 | 0 | 8.67713E-06 | 2.45288E-09 | 0 | 0 |
| 26 | 0 | -1.85346E-05 | 3.98364E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | the lens table of Example 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 70.24 | mm | 0.281 | printed | the lens table of Example 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.28 | mm | 0.269 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | the lens table of Example 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.45 | mm | 0.322 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20100220400_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
