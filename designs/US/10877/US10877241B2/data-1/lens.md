# Zoom lens, 17 elements, 72.1 to 194.99 mm, f/2.89

- lens: US10877241B2/data-1
- source: US10877241B2
- example: Numerical Data 1, in text.md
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
17 elements and 3 aspheric surfaces. The focal length is 72.1 to 194.99 mm at f/2.89, with a
half field of 16.7 to 6.33 degrees. The table gives 3 positions.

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
| 1 | 72.1 | 2.89 | 16.7 | 6.26 | 9.28 | 9.26 | 7.95 | 13.85 | 17.93 | 13.337313 |
| 2 | 117.2 | 2.89 | 10.46 | 41.78 | 7.16 | 12.59 | 4.62 | 8.82 | 17.11 | 21.298916 |
| 3 | 194.99 | 2.89 | 6.33 | 66.27 | 2.33 | 16.02 | 1.18 | 1.36 | 21.65 | 29.066521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.939 | 7.87 | 1.497 / 81.5 | element 1 |
| 2 | 607.683 | 0.2 | air | |
| 3 | 110.004 | 2.7 | 1.6134 / 44.3 | element 2 |
| 4 | 53.49 | 0.1 | air | |
| 5 | 53.73 | 12.43 | 1.43875 / 94.7 | element 3 |
| 6 | 3390.259 | d6 | air | |
| 7 | -1019.669 | 1.4 | 1.59522 / 67.7 | element 4 |
| 8 | 67.179 | 3.69 | air | |
| 9 | -87.581 | 1.4 | 1.76385 / 48.5 | element 5 |
| 10 | 46.336 | 4.29 | 1.85478 / 24.8 | element 6 |
| 11 | 332.483 | d11 | air | |
| 12 | infinity | 0.5 | air | stop |
| 13 | 55.423 | 7.62 | 1.497 / 81.5 | element 7, asphere |
| 14 | -81.526 | d14 | air | |
| 15 | -35.517 | 1.5 | 1.5927 / 35.3 | element 8 |
| 16 | 67.83 | 4.02 | 1.84666 / 23.8 | element 9 |
| 17 | -152.316 | d17 | air | |
| 18 | 135.33 | 1.5 | 2.0509 / 26.9 | element 10 |
| 19 | 38.052 | 8.7 | 1.497 / 81.5 | element 11 |
| 20 | -40.283 | 1.06 | air | |
| 21 | -31.42 | 1.5 | 1.90043 / 37.4 | element 12 |
| 22 | -42.308 | 0.2 | air | |
| 23 | 77.449 | 7.14 | 1.48749 / 70.2 | element 13 |
| 24 | -50.845 | 0.2 | air | |
| 25 | 54.91 | 4.18 | 1.72916 / 54.7 | element 14 |
| 26 | 361.257 | d26 | air | |
| 27 | 122.37 | 1.1 | 1.59349 / 67 | element 15 |
| 28 | 25.095 | d28 | air | |
| 29 | -113.404 | 3.48 | 1.85478 / 24.8 | element 16 |
| 30 | -46.768 | 6.58 | air | |
| 31 | -23.188 | 2 | 1.58313 / 59.4 | element 17, asphere |
| 32 | -73.788 | d32 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.02194E-06 | 1.17568E-09 | 3.55948E-13 | 0 |
| 31 | -9.20301E-01 | 3.85280E-06 | -4.23759E-09 | 2.33288E-11 | -5.19248E-14 |
| 32 | 0 | -7.12420E-07 | -2.81460E-09 | 8.93827E-12 | -2.50517E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Numerical Data 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.34 | mm | 0.0534 | printed | lens table of Numerical Data 1 in text.md |
| f_2 | focal length | position 2 | 117.2 | mm | 0.469 | printed | lens table of Numerical Data 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.32 | mm | 0.0853 | printed | lens table of Numerical Data 1 in text.md |
| f_3 | focal length | position 3 | 194.99 | mm | 0.78 | printed | lens table of Numerical Data 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.07 | mm | 0.116 | printed | lens table of Numerical Data 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
