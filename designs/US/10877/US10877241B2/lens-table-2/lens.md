# Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89

- lens: US10877241B2/lens-table-2
- source: US10877241B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 194.99
- f_number: 2.89
- half_field_deg: 16.7 to 6.33
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 4 aspheric surfaces. The focal length is 72.1 to 194.99 mm at f/2.89, with a half
field of 16.7 to 6.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.89 | 16.7 | 4.31 | 19.53 | 8.25 | 5.19 | 11.57 | 22.75 | 13.163584 |
| 2 | 118.53 | 2.89 | 10.34 | 38.33 | 8.61 | 9.68 | 3.76 | 8.99 | 19.36 | 19.134271 |
| 3 | 194.99 | 2.89 | 6.33 | 65.15 | 2.19 | 12.28 | 1.16 | 0.99 | 23.75 | 22.762089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.123 | 7.6 | 1.53775 / 74.7 | element 1, asphere |
| 2 | 395.909 | 0.2 | air | asphere |
| 3 | 104.477 | 2.8 | 1.6134 / 44.3 | element 2 |
| 4 | 50.193 | 0.1 | air |  |
| 5 | 50.367 | 13.35 | 1.43387 / 95.1 | element 3 |
| 6 | 2020.071 | d6 | air |  |
| 7 | -541.6 | 1.6 | 1.76385 / 48.5 | element 4 |
| 8 | 63.772 | 3.76 | air |  |
| 9 | -70.848 | 1.4 | 1.59522 / 67.7 | element 5 |
| 10 | 66.96 | 3.06 | 1.85478 / 24.8 | element 6 |
| 11 | 532.626 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 45.242 | 7.06 | 1.497 / 81.5 | element 7, asphere |
| 14 | -75.602 | d14 | air | asphere |
| 15 | -32.197 | 1.5 | 1.54072 / 47.2 | element 8 |
| 16 | 53.953 | 3.21 | 1.84666 / 23.8 | element 9 |
| 17 | 569.16 | d17 | air |  |
| 18 | 162.344 | 3.95 | 1.59349 / 67 | element 10 |
| 19 | -60.414 | 0.15 | air |  |
| 20 | 304.624 | 1.6 | 2.0509 / 26.9 | element 11 |
| 21 | 32.443 | 7.52 | 1.497 / 81.5 | element 12 |
| 22 | -79.721 | 0.15 | air |  |
| 23 | 43.634 | 4.5 | 1.59551 / 39.2 | element 13 |
| 24 | 393.6 | 0.15 | air |  |
| 25 | 62.576 | 4.15 | 1.59349 / 67 | element 14 |
| 26 | -376.353 | d26 | air |  |
| 27 | 160.904 | 1.1 | 1.59522 / 67.7 | element 15 |
| 28 | 24.26 | d28 | air |  |
| 29 | -255.241 | 3.39 | 1.85478 / 24.8 | element 16 |
| 30 | -61.402 | 3.68 | air |  |
| 31 | -24.292 | 2 | 1.497 / 81.5 | element 17 |
| 32 | -86.058 | d32 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.53025 | -3.08663E-06 | 1.48626E-08 | -5.30224E-11 | 5.71026E-14 |
| 2 | 0 | -4.22388E-06 | 9.26149E-09 | -3.61802E-11 | 3.18024E-14 |
| 13 | 0 | -1.53384E-06 | -6.47368E-11 | 1.02903E-12 | 1.95023E-14 |
| 14 | 0 | 2.54451E-08 | -2.08371E-09 | 6.969E-12 | 6.62087E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.16 | mm | 0.0526 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 118.53 | mm | 0.474 | printed | lens table of Lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.13 | mm | 0.0765 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 194.99 | mm | 0.78 | printed | lens table of Lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.74 | mm | 0.0975 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
