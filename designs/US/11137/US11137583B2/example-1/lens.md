# Zoom lens, 10 elements, 20.61 to 83 mm, f/3.65 to 5.8

- lens: US11137583B2/example-1
- source: US11137583B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 83
- f_number: 3.65 to 5.8
- half_field_deg: 6 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 20.61 to 83 mm at f/3.65 to 5.8, with a
half field of 6 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 3.65 | 6 | 51.55 | 1.38 | 4.31 | 6.6 | 9.102201 |
| 2 | 43.52 | 5.6 | 6 | 19.68 | 0.66 | 5.04 | 2.18 | 34.707998 |
| 3 | 83 | 5.8 | 12 | 0.89 | 0.5 | 5.03 | 0.85 | 70.011482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.919 | 1.76 | 1.59349 / 67 | element 1 |
| 2 | 22.313 | 20.21 | air |  |
| 3 | -91.148 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 211.982 | 0.15 | air | asphere |
| 5 | 98.769 | 3.06 | 1.92286 / 18.9 | element 3 |
| 6 | 523.221 | d6 | air |  |
| 7 | infinity | 1.11 | air |  |
| 8 | 30.236 | 2.44 | 1.43875 / 94.7 | element 4 |
| 9 | 94.436 | 6.77 | air |  |
| 10 | 17.405 | 7.25 | 1.43875 / 94.7 | element 5 |
| 11 | -48.54 | 0.15 | air |  |
| 12 | -72.393 | 1.72 | 1.6968 / 55.5 | element 6, asphere |
| 13 | -51.407 | 0.5 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | 741.421 | 0.7 | 1.85025 / 30.1 | element 7 |
| 16 | 19.63 | 5.88 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | 78.348 | 5.13 | 1.5927 / 35.3 | element 8 |
| 19 | -27.791 | d19 | air |  |
| 20 | 80.319 | 2.5 | 1.52996 / 55.8 | element 9, asphere |
| 21 | 61.429 | 9.22 | air | asphere |
| 22 | -21.575 | 1.3 | 1.8061 / 40.9 | element 10 |
| 23 | -58.018 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.57735E-06 | -4.2314E-08 | 9.37701E-11 | -1.93623E-14 | -8.37621E-17 |
| 4 | 0 | 1.46115E-06 | -4.39763E-08 | 8.12741E-11 | 2.5353E-14 | -1.70992E-16 |
| 12 | 0 | -7.8603E-05 | 2.75306E-07 | 4.71828E-09 | -3.73239E-11 | 8.2157E-14 |
| 13 | 0 | -4.18004E-05 | 3.35351E-07 | 3.77339E-09 | -3.11773E-11 | 7.09781E-14 |
| 20 | 0 | 3.10668E-05 | 1.27895E-07 | -1.2956E-09 | 1.02484E-11 | -1.875E-14 |
| 21 | 0 | 2.54527E-05 | 1.27013E-07 | -1.31732E-09 | 9.9619E-12 | -7.65908E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 43.52 | mm | 0.174 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.75 | mm | 0.139 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.08 | mm | 0.28 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
