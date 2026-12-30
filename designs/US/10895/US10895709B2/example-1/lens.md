# Zoom lens, 15 elements, 5.59 to 7.88 mm, f/2.77 to 2.8

- lens: US10895709B2/example-1
- source: US10895709B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 5.59 to 7.88
- f_number: 2.77 to 2.8
- half_field_deg: 89.94 to 89.36
- wavelength_um: 0.4861
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image capturing apparatus
including the same". It has 15 elements and 5 aspheric surfaces. The focal length is 5.59 to 7.88 mm
at f/2.77 to 2.8, with a half field of 89.94 to 89.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4861 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.59 | 2.77 | 89.94 | 22.04 | 9.2 | 6.87 | 4.02 | 11.650901 |
| 2 | 7.1 | 2.8 | 89.94 | 6.36 | 10.83 | 3.17 | 4.16 | 12.223453 |
| 3 | 7.88 | 2.8 | 89.36 | 1 | 11.37 | 1 | 3.4 | 12.687395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.932 | 4 | 1.76385 / 48.5 | element 1 |
| 2 | 40 | 18.84 | air | |
| 3 | 144.974 | 3.35 | 1.59522 / 67.7 | element 2, asphere |
| 4 | 35.732 | d4 | air | |
| 5 | 33.765 | 1.9 | 1.59522 / 67.7 | element 3 |
| 6 | 11.603 | d6 | air | asphere |
| 7 | -68.622 | 1 | 1.59522 / 67.7 | element 4, asphere |
| 8 | 17.187 | 2.63 | air | asphere |
| 9 | 39.671 | 6.27 | 1.85478 / 24.8 | element 5 |
| 10 | -47.71 | d10 | air | |
| 11 | 31.182 | 3.02 | 1.56122 / 44.6 | element 6 |
| 12 | -15.079 | 2 | 1.80886 / 33 | element 7 |
| 13 | -53.124 | 3.89 | air | |
| 14 | infinity | 1 | air | stop |
| 15 | 21.586 | 1.65 | 1.59522 / 67.7 | element 8 |
| 16 | -259.436 | 1.26 | air | |
| 17 | -1918.264 | 1.23 | 1.497 / 81.5 | element 9 |
| 18 | -50.078 | 1.1 | 1.6134 / 44.3 | element 10 |
| 19 | 18.998 | 1.56 | air | |
| 20 | 30.256 | 1 | 1.85478 / 24.8 | element 11 |
| 21 | 15.648 | 4.95 | 1.43875 / 94.7 | element 12 |
| 22 | -36.503 | d22 | air | |
| 23 | 35.182 | 1.5 | 1.85478 / 24.8 | element 13 |
| 24 | 20.448 | 7.53 | 1.59522 / 67.7 | element 14 |
| 25 | -40.003 | 0.15 | air | |
| 26 | 20.56 | 5.7 | 1.804 / 46.6 | element 15 |
| 27 | 26.12 | d27 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.16945E-06 | -2.92242E-09 | 1.08638E-12 | -3.77831E-17 |
| 6 | 0 | 3.94747E-05 | 7.77268E-08 | -4.35018E-09 | 4.38569E-11 |
| 7 | 0 | -6.44646E-05 | 1.20102E-07 | 5.61532E-10 | -1.25473E-11 |
| 8 | 0 | -1.35635E-04 | -7.82700E-08 | 3.79122E-10 | -2.98096E-12 |
| 27 | 0 | 4.77288E-06 | -6.05949E-09 | -1.35874E-10 | -2.79501E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.59 | mm | 0.0224 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.65 | mm | 0.0466 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.23 | mm | 0.0489 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 7.88 | mm | 0.0315 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.69 | mm | 0.0508 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
