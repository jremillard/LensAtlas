# Zoom lens, 17 elements, 16.48 to 33.95 mm, f/4

- lens: US10379319B2/example-6
- source: US10379319B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4
- half_field_deg: 54 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 17 elements and 7 aspheric surfaces. The focal length is 16.48 to
33.95 mm at f/4, with a half field of 54 to 31.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4 | 54 | 26.758 | 2 | 6.93 | 3.85 | 18.059947 |
| 2 | 25.21 | 4 | 39.8 | 8.756 | 5.495 | 3.434 | 17.737 | 18.053602 |
| 3 | 33.95 | 4 | 31.8 | 0.5 | 7.43 | 1.5 | 32.161 | 18.061048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.63662 | 2 | 1.8208 / 42.7 | element 1, asphere |
| 2 | 19.03463 | 6.4 | air | asphere |
| 3 | 59.00594 | 2 | 1.90043 / 37.4 | element 2 |
| 4 | 25.04291 | 12.879 | air |  |
| 5 | -34.42001 | 2 | 1.49782 / 82.6 | element 3 |
| 6 | -220.10809 | 0.15 | air |  |
| 7 | 110.12188 | 5.234 | 2.001 / 29.1 | element 4 |
| 8 | -94.03704 | d8 | air |  |
| 9 | 34.70954 | 8.195 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -22.32702 | 1.5 | 1.64013 / 58.3 | element 6 |
| 11 | -56.97811 | 0.15 | air |  |
| 12 | 143.57014 | 1.5 | 1.51742 / 52.2 | element 7 |
| 13 | 29.47978 | 7.532 | air |  |
| 14 | 25.69484 | 1.5 | 1.79504 / 28.7 | element 8 |
| 15 | 18.3164 | 7.768 | 1.48749 / 70.3 | element 9 |
| 16 | -37.27717 | 1.5 | 1.73708 / 28.4 | element 10 |
| 17 | -69.75583 | d17 | air |  |
| 18 | infinity | 4 | air |  |
| 19 | -172.99604 | 1.5 | 1.744 / 44.8 | element 11 |
| 20 | 25.25276 | 3.145 | 1.80244 / 25.6 | element 12 |
| 21 | 65.66381 | 1 | air | asphere |
| 22 | infinity | d22 | air |  |
| 23 | 28.13736 | 7.994 | 1.49782 / 82.6 | element 13 |
| 24 | -39.84408 | 1.5 | 1.88202 / 37.2 | element 14 |
| 25 | -55.75469 | 0.15 | air | asphere |
| 26 | 79.86144 | 1.5 | 1.90043 / 37.4 | element 15 |
| 27 | 18.03173 | 8.303 | 1.49782 / 82.6 | element 16 |
| 28 | 109.39627 | d28 | air |  |
| 29 | -135 | 5.201 | 1.7725 / 49.5 | element 17, asphere |
| 30 | -43.87168 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -1.65798E-06 | 2.891887E-09 | -2.10545E-12 | 1.01969E-15 |
| 2 | -0.8479 | -3.98735E-06 | 1.20818E-08 | -2.5096E-11 | 4.32957E-14 |
| 9 | 0 | -5.15908E-06 | 1.64281E-09 | 0 | 0 |
| 21 | 0.8927 | -3.3532E-07 | -5.17749E-08 | 8.91765E-10 | -5.73216E-12 |
| 25 | 0 | 1.10647E-05 | 2.12638E-08 | -1.45298E-10 | 1.80548E-13 |
| 29 | 0 | 9.5472E-06 | -3.28939E-08 | 9.31216E-11 | -9.94866E-14 |
| 30 | 0 | 1.57892E-05 | -4.68421E-08 | 1.10504E-10 | -1.06766E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.06 | mm | 0.0722 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 25.21 | mm | 0.101 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.054 | mm | 0.0722 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.063 | mm | 0.0723 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. The picture hardly changes.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
