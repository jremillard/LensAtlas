# Zoom lens, 17 elements, 15.45 to 33.95 mm, f/2.83

- lens: US10379319B2/example-4
- source: US10379319B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 33.95
- f_number: 2.83
- half_field_deg: 56.2 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 17 elements and 7 aspheric surfaces. The focal length is 15.45 to
33.95 mm at f/2.83, with a half field of 56.2 to 31.8 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.83 | 56.2 | 32.66 | 1.5 | 7.19 | 3.889 | 18.066916 |
| 2 | 25.21 | 2.83 | 40 | 9.394 | 5.658 | 3.032 | 19.76 | 18.070112 |
| 3 | 33.95 | 2.83 | 31.8 | 0.5 | 7.19 | 1.5 | 34.93 | 18.058644 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.32721 | 2 | 1.8208 / 42.7 | element 1, asphere |
| 2 | 22.4225 | 6.533 | air | asphere |
| 3 | 40.43903 | 2 | 1.90043 / 37.4 | element 2 |
| 4 | 22.79897 | 18.443 | air |  |
| 5 | -36.72174 | 2 | 1.49782 / 82.6 | element 3 |
| 6 | 108.66132 | 0.15 | air |  |
| 7 | 86.07473 | 6.091 | 2.001 / 29.1 | element 4 |
| 8 | -113.52466 | d8 | air |  |
| 9 | 56.20536 | 8.334 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -34.82724 | 1.5 | 1.62896 / 51.8 | element 6 |
| 11 | -62.67282 | 0.15 | air |  |
| 12 | 1521.9169 | 1.5 | 1.51742 / 52.2 | element 7 |
| 13 | 63.48881 | 6.126 | air |  |
| 14 | 32.18721 | 1.5 | 1.83207 / 24.9 | element 8 |
| 15 | 23.97842 | 11.952 | 1.48749 / 70.3 | element 9 |
| 16 | -42.36534 | 1.5 | 1.79889 / 25.4 | element 10 |
| 17 | -64.06791 | d17 | air |  |
| 18 | infinity | 4 | air |  |
| 19 | -402.90754 | 1.5 | 1.744 / 44.8 | element 11 |
| 20 | 29.51707 | 4.016 | 1.80244 / 25.6 | element 12 |
| 21 | 67.51202 | 1 | air | asphere |
| 22 | infinity | d22 | air |  |
| 23 | 30.01453 | 8.025 | 1.49782 / 82.6 | element 13 |
| 24 | -48.32228 | 1.5 | 1.88202 / 37.2 | element 14 |
| 25 | -80.74589 | 0.15 | air | asphere |
| 26 | 73.99805 | 1.5 | 1.90043 / 37.4 | element 15 |
| 27 | 19.28578 | 8.991 | 1.49782 / 82.6 | element 16 |
| 28 | 131.61654 | d28 | air |  |
| 29 | -135 | 5.02 | 1.7725 / 49.5 | element 17, asphere |
| 30 | -45.9044 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0745 | -1.57852E-06 | 2.55869E-09 | -1.24755E-12 | 2.99043E-16 |
| 2 | -0.7175 | -5.25879E-06 | 2.99379E-09 | -1.07006E-13 | 2.38338E-15 |
| 9 | 0 | -3.4438E-06 | 6.36234E-10 | 0 | 0 |
| 21 | -0.4023 | -1.14555E-08 | -6.90561E-09 | 2.24606E-11 | -2.11799E-15 |
| 25 | 0 | 8.46457E-06 | -1.83245E-09 | 1.13124E-11 | -6.67256E-14 |
| 29 | 0 | 1.35371E-05 | -4.85133E-08 | 1.04081E-10 | -9.31604E-14 |
| 30 | 0 | 2.00382E-05 | -5.78531E-08 | 1.07159E-10 | -8.91147E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.067 | mm | 0.0723 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 25.21 | mm | 0.101 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.07 | mm | 0.0723 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.058 | mm | 0.0722 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
