# Zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12

- lens: US9086562B2/example-7
- source: US9086562B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.75
- f_number: 4.12
- half_field_deg: 37.33 to 15.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 14
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.75 mm at f/4.12, with a half field
of 37.33 to 15.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 37.33 | 1 | 12.971 | 7.503 | 5.977 | 25.912 |
| 2 | 45.5 | 4.12 | 24.62 | 13.12 | 5.879 | 6.037 | 7.443 | 33.047 |
| 3 | 72.75 | 4.12 | 15.87 | 22.636 | 1.5 | 2 | 11.48 | 47.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.282 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 32.676 | 10.099 | 1.59489 / 68.62 | element 2 |
| 3 | 74.923 | 0.6 | air |  |
| 4 | 60.278 | 3.8 | 1.6998 / 55.46 | element 3 |
| 5 | 119.305 | d5 | air |  |
| 6 | 99.412 | 0.08 | 1.5529 / 45 | element 4, asphere |
| 7 | 87.483 | 1.2 | 1.7469 / 49.22 | element 5 |
| 8 | 12.076 | 6.716 | air |  |
| 9 | -2366.58 | 0.9 | 1.80932 / 39.64 | element 6 |
| 10 | 55.943 | 0.5 | air |  |
| 11 | 34.051 | 3.539 | 1.85505 / 23.78 | element 7 |
| 12 | -53.349 | 0.471 | air |  |
| 13 | -31.279 | 0.9 | 1.81081 / 40.73 | element 8, asphere |
| 14 | -199.904 | d14 | air |  |
| 15 | 174.339 | 2.356 | 1.59412 / 67.02 | element 9, asphere |
| 16 | -34.914 | 2.5 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 16.764 | 1.6 | 1.59489 / 68.62 | element 10 |
| 19 | 24.52 | 3.281 | air |  |
| 20 | -43.782 | 0.8 | 1.91048 / 31.31 | element 11 |
| 21 | 19.371 | 2.988 | 1.56605 / 60.83 | element 12 |
| 22 | -341.217 | 3.407 | air |  |
| 23 | 33.14 | 6 | 1.6998 / 55.46 | element 13, asphere |
| 24 | -20.401 | d24 | air | asphere |
| 25 | 329.992 | 0.8 | 1.62518 / 58.16 | element 14 |
| 26 | 27.93 | d26 | air | asphere |
| 27 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.097E-05 | -5.1159E-08 | 1.1353E-10 | -2.0615E-13 |
| 13 | 0 | 1.5066E-05 | 8.2319E-08 | -6.0664E-10 | 5.8657E-12 |
| 15 | 0 | -2.9241E-05 | -1.4208E-07 | 2.307E-09 | -2.4702E-11 |
| 16 | 0 | -2.4753E-05 | -9.9558E-08 | 1.5608E-09 | -1.9117E-11 |
| 23 | 0 | -2.6731E-05 | 6.2249E-08 | -4.1132E-10 | 6.0578E-13 |
| 24 | 0 | 1.8488E-05 | -8.6537E-10 | -1.9515E-11 | -6.41E-13 |
| 26 | 0 | -2.6862E-06 | 1.5049E-09 | 2.4153E-10 | -1.2941E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 72.75 | mm | 0.291 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 11 of the 12 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
