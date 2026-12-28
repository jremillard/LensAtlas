# Zoom lens, 14 elements, 3.858 to 54.586 mm, f/1.62 to 3.74

- lens: US10295802B2/example-3
- source: US10295802B2
- example: Example 3, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.858 to 54.586
- f_number: 1.62 to 3.74
- half_field_deg: 46.8 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system and image pickup apparatus
using the same". It has 14 elements and 7 aspheric surfaces. The focal length is 3.858 to 54.586 mm
at f/1.62 to 3.74, with a half field of 46.8 to 4.05 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.858 | 1.616 | 46.8 | 0.701 | 38.792 | 25.31 | 1.806 | 3.3 | 3.498632 |
| 2 | 13.681 | 2.718 | 15.8 | 19.946 | 19.547 | 5.263 | 8.048 | 17.105 | 3.498346 |
| 3 | 54.586 | 3.743 | 4.05 | 37.993 | 1.5 | 1.201 | 22.22 | 6.995 | 3.498561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.913 | 1.6 | 1.92119 / 23.96 | element 1 |
| 2 | 35.025 | 6.931 | 1.51633 / 64.14 | element 2 |
| 3 | 275.273 | 0.25 | air |  |
| 4 | 42.405 | 4.6 | 1.91082 / 35.25 | element 3 |
| 5 | 264.575 | d5 | air |  |
| 6 | 264.575 | 0.95 | 1.788 / 47.37 | element 4 |
| 7 | 10.9 | 5.812 | air |  |
| 8 | -120.313 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 15.518 | 5.151 | air | asphere |
| 10 | 45.483 | 2.7 | 1.92286 / 20.88 | element 6 |
| 11 | -120.498 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 19.628 | 4.725 | 1.8061 / 40.88 | element 7, asphere |
| 14 | -850 | 5.541 | air | asphere |
| 15 | 28.431 | 0.65 | 1.85478 / 24.8 | element 8 |
| 16 | 10.174 | 5.15 | 1.497 / 81.54 | element 9 |
| 17 | -30.905 | d17 | air |  |
| 18 | -58.733 | 0.7 | 1.58313 / 59.38 | element 10, asphere |
| 19 | 11.744 | d19 | air | asphere |
| 20 | 13.004 | 3.8 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -25.125 | 0.5 | 1.60562 / 43.7 | element 12 |
| 22 | -850 | 3.5 | air |  |
| 23 | 18.32 | 0.6 | 2.001 / 29.13 | element 13 |
| 24 | 8.4 | 5.727 | 1.63854 / 55.38 | element 14 |
| 25 | -31.484 | 1.986 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 1.5897E-04 | -4.6243E-06 | 6.0294E-08 | -4.3744E-10 | 1.4215E-12 | 0 |
| 9 | 0 | 5.4622E-05 | -4.8681E-06 | 6.2006E-08 | -4.3749E-10 | 1.3677E-12 | 0 |
| 13 | 0 | -8.0152E-07 | -3.4395E-07 | 9.0517E-09 | -1.4953E-10 | 9.3464E-13 | 0 |
| 14 | 0 | 2.4705E-05 | -4.0759E-07 | 1.0962E-08 | -2.0152E-10 | 1.4434E-12 | 0 |
| 18 | 0 | 1.5541E-04 | -6.7393E-06 | 2.3846E-07 | -5.0744E-09 | 5.5675E-11 | 0 |
| 19 | 0 | 1.4156E-04 | -9.5105E-06 | 3.6964E-07 | -8.929E-09 | 1.0492E-10 | 0 |
| 20 | 0 | -4E-05 | -8E-07 | 2.45E-08 | -4.03E-10 | 1.6334E-12 | 9.555E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.858 | mm | 0.0154 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.8 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 13.681 | mm | 0.0547 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 54.586 | mm | 0.218 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
