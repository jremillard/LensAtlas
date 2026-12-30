# Zoom lens, 11 elements, 4.3 to 46.1 mm, f/2.8 to 3.7

- lens: US7190529B2/example-2
- source: US7190529B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 46.1
- f_number: 2.8 to 3.7
- half_field_deg: 38.384 to 4.087
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 11 elements and 3 aspheric
surfaces. The focal length is 4.3 to 46.1 mm at f/2.8 to 3.7, with a half field of 38.384 to 4.087
degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.8 | 38.384 | 0.5 | 13.86 | 10.06 | 1.24 | 2.83 |
| 2 | 14.1 | 3.22 | 13.235 | 10.72 | 3.72 | 3.17 | 4.81 | 6.15 |
| 3 | 46.1 | 3.7 | 4.087 | 21.38 | 1.5 | 0.8 | 11.33 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.31 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 25.445 | 5.44 | 1.48749 / 70.23 | element 2 |
| 3 | 1354.174 | 0.5 | air |  |
| 4 | 25.997 | 3.83 | 1.816 / 46.62 | element 3 |
| 5 | 96.489 | d5 | air |  |
| 6 | 69.782 | 1 | 1.883 / 40.76 | element 4 |
| 7 | 6.25 | 3.62 | air |  |
| 8 | -18.401 | 0.9 | 1.58313 / 59.46 | element 5 |
| 9 | 11.928 | 1.26 | air |  |
| 10 | 26.362 | 2.42 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -29.463 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.321 | 2.44 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 17.328 | 0.71 | air | asphere |
| 15 | 13.553 | 3.42 | 1.84666 / 23.78 | element 8 |
| 16 | 6.447 | 5.48 | 1.497 / 81.54 | element 9 |
| 17 | -7.601 | 1.64 | air |  |
| 18 | -5.45 | 0.9 | 1.801 / 34.97 | element 10 |
| 19 | -12.512 | d19 | air |  |
| 20 | 13.371 | 2.8 | 1.48749 / 70.23 | element 11 |
| 21 | -27.604 | d21 | air |  |
| 22 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.9053E-04 | 1.103E-07 | 3.29181E-08 | -5.208E-10 |
| 13 | 0 | 8.63126E-06 | -1.75048E-06 | 2.90637E-07 | -4.89875E-09 |
| 14 | 0 | 3.71933E-04 | 3.1763E-06 | 4.16894E-07 | -4.32092E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 46.1 | mm | 0.184 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
