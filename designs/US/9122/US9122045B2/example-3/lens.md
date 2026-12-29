# Zoom lens, 14 elements, 1 to 1.7 mm, f/1.6

- lens: US9122045B2/example-3
- source: US9122045B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.6
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Projection zoom lens and projection type
display device". It has 14 elements and 2 aspheric surfaces. The focal length is 1 to 1.7 mm at
f/1.6, with a half field of 26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 26 | 1.189 | 0.994 | 0.245 | 0.18 | 0.017 | -0.005934 |
| 2 | 1.37 | 1.72 | 19.4 | 0.628 | 0.675 | 0.307 | 0.68 | 0.333 | -0.009726 |
| 3 | 1.7 | 2.01 | 15.7 | 0.371 | 0.235 | 0.438 | 1.07 | 0.508 | -0.012423 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.054 | 0.178 | 1.491 / 57.58 | element 1, asphere |
| 2 | -43.887 | 0.541 | air | asphere |
| 3 | -2.313 | 0.066 | 1.5891 / 61.14 | element 2 |
| 4 | 1.966 | d4 | air |  |
| 5 | 9.287 | 0.194 | 1.804 / 46.57 | element 3 |
| 6 | -5.374 | 0.007 | air |  |
| 7 | 2.716 | 0.316 | 1.801 / 34.97 | element 4 |
| 8 | -3.711 | 0.062 | 1.8052 / 25.42 | element 5 |
| 9 | 43.6 | d9 | air |  |
| 10 | -3.364 | 0.057 | 1.5481 / 45.79 | element 6 |
| 11 | 1.632 | 0.354 | 1.618 / 63.33 | element 7 |
| 12 | -2.95 | d12 | air |  |
| 13 | 1.935 | 0.127 | 1.804 / 46.57 | element 8 |
| 14 | 4.36 | d14 | air |  |
| 15 | -2.991 | 0.041 | 1.5673 / 42.82 | element 9 |
| 16 | 1.207 | 0.139 | air |  |
| 17 | -6.742 | 0.113 | 1.7995 / 42.22 | element 10 |
| 18 | -1.644 | 0.052 | air |  |
| 19 | -0.945 | 0.045 | 1.7847 / 26.29 | element 11 |
| 20 | 1.597 | 0.252 | 1.7292 / 54.68 | element 12 |
| 21 | -1.633 | 0.283 | air |  |
| 22 | 20.659 | 0.19 | 1.8 / 29.84 | element 13 |
| 23 | -2.366 | d23 | air |  |
| 24 | 2.753 | 0.248 | 1.618 / 63.33 | element 14 |
| 25 | -3.461 | 0.55 | air |  |
| 26 | infinity | 1.034 | 1.5163 / 64.14 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.50823 | 2.3913E-01 | 7.2491E-01 | -2.29997E+00 | 2.79373E+00 | -1.52812E+00 | 1.7657E-01 | -1.0026E-01 |
| 2 | 178.1609 | 2.7236E-01 | 1.6616E-01 | 6.928E-01 | -6.57481E+00 | 1.72104E+01 | -2.29427E+01 | 1.46132E+01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 1.04944E+00 | -2.08461E+00 | 1.90525E+00 | -4.3687E-01 | -4.5186E-01 | 2.3609E-01 |
| 2 | -4.1439E-01 | 9.2439E-01 | -1.89029E+01 | 3.03862E+01 | -2.06263E+01 | 5.45742E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
