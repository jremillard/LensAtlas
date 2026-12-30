# Camera lens, 15 elements, 24.56 mm, f/1.45

- lens: US10551599B2/embodiment-9
- source: US10551599B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.56
- f_number: 1.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Soft focus optical system, soft focus
adapter, soft focus lens, and image pickup apparatus". It has 15 elements and 2 aspheric surfaces.
The focal length is 24.56 mm at f/1.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.88 | 2.99 | 1.83481 / 42.7 | element 1 |
| 2 | 27.026 | 8.34 | air |  |
| 3 | 71.747 | 3 | 1.58313 / 59.4 | element 2 |
| 4 | 25.706 | 6.93 | air | asphere |
| 5 | 92.706 | 4.95 | 1.883 / 40.8 | element 3 |
| 6 | -127.713 | 0.7 | air |  |
| 7 | -97.467 | 2.5 | 1.497 / 81.5 | element 4 |
| 8 | 39.023 | 5.83 | 1.83481 / 42.7 | element 5 |
| 9 | -1070.546 | 3.79 | air |  |
| 10 | 46.333 | 5.98 | 1.83481 / 42.7 | element 6 |
| 11 | -47.248 | 1.9 | 1.54814 / 45.8 | element 7 |
| 12 | 21.482 | 5.07 | air |  |
| 13 | -53.687 | 1.4 | 1.65412 / 39.7 | element 8 |
| 14 | 197.561 | 0.15 | air |  |
| 15 | 29.239 | 6.73 | 1.43387 / 95.1 | element 9 |
| 16 | -44.333 | 2.59 | air |  |
| 17 | infinity | 7.21 | air | stop |
| 18 | -17.904 | 3.78 | 1.60311 / 60.6 | element 10 |
| 19 | -15.383 | 2.15 | 1.80518 / 25.4 | element 11 |
| 20 | -48.206 | 0.25 | air |  |
| 21 | 97.922 | 8.54 | 1.618 / 63.3 | element 12 |
| 22 | -29.308 | 0.25 | air |  |
| 23 | -162.434 | 5.28 | 1.804 / 46.6 | element 13, asphere |
| 24 | -36.488 | 0.2 | air |  |
| 25 | 45.104 | 2 | 1.91082 / 35.3 | element 14 |
| 26 | 29.184 | 4.64 | 1.5927 / 35.3 | element 15 |
| 27 | 51.116 | 32.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.5766E-06 | -9.40593E-09 | 5.84881E-12 | -3.17028E-14 |
| 23 | 0 | -1.09975E-05 | -1.48146E-09 | -9.36205E-12 | -5.31145E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.56 | mm | 0.0982 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 32.73 | mm | 0.131 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
