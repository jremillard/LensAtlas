# Zoom lens, 12 elements, 22.7 to 67.9 mm, f/4.21 to 5.88

- lens: US11314066B2/example-11
- source: US11314066B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 4.21 to 5.88
- half_field_deg: 46.34 to 16.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 12 elements and 3
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/4.21 to 5.88, with a half field of 46.34
to 16.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d15 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 4.21 | 46.34 | 62.024 | 1.536 | 2.2 | 25.74 | 3.523 | 14.577 | 14.188671 |
| 2 | 50 | 5.58 | 23.11 | 9.333 | 1.576 | 6.706 | 8.889 | 29.546 | 14.391 | 21.346925 |
| 3 | 67.9 | 5.88 | 16.82 | 2.263 | 1 | 19.808 | 12.359 | 31.736 | 7.819 | 26.734707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 30.1702 | 13.784 | air | asphere |
| 3 | -1991.6463 | 2.1 | 1.59349 / 67 | element 2 |
| 4 | 33.7055 | 8.364 | 2.001 / 29.13 | element 3 |
| 5 | 89.6077 | d5 | air |  |
| 6 | 108.4958 | 8.489 | 1.801 / 34.92 | element 4 |
| 7 | -30.7757 | 1.5 | 1.80518 / 25.45 | element 5 |
| 8 | -204.3062 | d8 | air |  |
| 9 | 45.1018 | 1.5 | 1.85 / 27.03 | element 6 |
| 10 | 24 | 9.603 | 1.59319 / 67.9 | element 7 |
| 11 | -88.4112 | d11 | air |  |
| 12 | infinity | 1.733 | air | stop |
| 13 | -63.2999 | 1.3 | 1.651 / 56.24 | element 8 |
| 14 | 36.042 | 2.727 | 1.90265 / 35.72 | element 9 |
| 15 | 90.4648 | d15 | air |  |
| 16 | 139.2934 | 5 | 1.48749 / 70.32 | element 10 |
| 17 | -72.754 | d17 | air |  |
| 18 | 554.8019 | 4.2 | 1.58913 / 61.15 | element 11 |
| 19 | -54.8898 | d19 | air | asphere |
| 20 | -29.0077 | 1.5 | 1.84666 / 23.8 | element 12, asphere |
| 21 | -45.1973 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.70839E-06 | 7.9592E-10 | 7.22303E-12 | -1.14971E-14 | 9.5108E-18 |
| 19 | 0 | 5.13891E-06 | -3.95654E-09 | 1.36188E-11 | -1.64821E-14 | 0 |
| 20 | 0 | 4.54393E-06 | -1.30549E-09 | 6.99274E-13 | 4.7145E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19 | mm | 0.0568 | printed | lens table of Example 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 46.34 deg, position 1 | 19.7 | mm | 0.394 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.35 | mm | 0.0854 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.73 | mm | 0.107 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
