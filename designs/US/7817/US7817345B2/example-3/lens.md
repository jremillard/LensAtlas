# Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65

- lens: US7817345B2/example-3
- source: US7817345B2
- example: Numerical Example 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.796 to 31.956
- f_number: 1.85 to 2.65
- half_field_deg: 29.2 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 15 elements and 2 aspheric surfaces. The focal length is 21.8 to 31.96 mm at f/1.85 to 2.65,
with a half field of 29.2 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d7 | d9 | d11 | d17 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.8 | 2100 | 1.85 | 29.2 | 3.4 | 31.8 | 25.45 | 1.86 | 2 | 0.7 | 4.902873 |
| 2 | 26.189 | 2100 | not given | not given | 3.4 | 19.21 | 22.88 | 8.26 | 2.11 | 9.34 | 4.901032 |
| 3 | 31.9 | 2100 | 2.65 | 20.9 | 3.4 | 7.38 | 14.42 | 21.71 | 2.49 | 15.8 | 4.92342 |
| 4 | 21.796 | 1200 | not given | not given | 4.19 | 31.01 | 25.45 | 1.86 | 2 | 0.7 | 4.905295 |
| 5 | 21.82 | 8700 | not given | not given | 2.57 | 32.63 | 25.45 | 1.86 | 2 | 0.7 | 4.901503 |
| 6 | 31.951 | 1200 | not given | not given | 4.19 | 6.58 | 14.42 | 21.71 | 2.49 | 15.8 | 4.933626 |
| 7 | 31.956 | 8700 | not given | not given | 2.57 | 8.2 | 14.42 | 21.71 | 2.49 | 15.8 | 4.925496 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.155 | 2 | 1.805 / 25.4 | element 1 |
| 2 | 20.604 | 6.48 | air |  |
| 3 | 70.343 | 3.2 | 1.529 / 55.8 | element 2, asphere |
| 4 | 27.417 | 12.04 | air | asphere |
| 5 | -24.965 | 1.7 | 1.487 / 70.2 | element 3 |
| 6 | 201.643 | 5.61 | 1.8 / 34.9 | element 4 |
| 7 | -49.877 | d7 | air |  |
| 8 | -51.434 | 3.04 | 1.834 / 37.1 | element 5 |
| 9 | -42.602 | d9 | air |  |
| 10 | 52.101 | 5.09 | 1.834 / 37.1 | element 6 |
| 11 | -817.882 | d11 | air |  |
| 12 | 99.407 | 4.87 | 1.487 / 70.2 | element 7 |
| 13 | -29.364 | 1.2 | 1.806 / 33.2 | element 8 |
| 14 | -645.94 | 2.02 | air |  |
| 15 | -50.174 | 2.7 | 1.805 / 25.4 | element 9 |
| 16 | -34.227 | 0.5 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -74.947 | 1.2 | 1.8 / 34.9 | element 10 |
| 19 | 22.829 | 7.18 | 1.589 / 61.1 | element 11 |
| 20 | -35.999 | d20 | air |  |
| 21 | -22.268 | 1.3 | 1.8 / 34.9 | element 12 |
| 22 | 72.709 | 6.44 | 1.487 / 70.2 | element 13 |
| 23 | -35.549 | 0.64 | air |  |
| 24 | 151.375 | 8.75 | 1.496 / 81.5 | element 14 |
| 25 | -30.807 | d25 | air |  |
| 26 | 82.937 | 3.85 | 1.805 / 25.4 | element 15 |
| 27 | -299.797 | 1.3 | air |  |
| 28 | infinity | 34.6 | 1.516 / 64.1 | glass block or cover glass |
| 29 | infinity | 4 | air |  |
| 30 | infinity | 21 | 1.805 / 25.4 | glass block or cover glass |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.994E-05 | -8.53E-08 | 2.529E-10 | -3.394E-13 | 1.099E-16 |
| 4 | 0 | 2.05E-05 | -9.984E-08 | 1.809E-10 | -1.919E-14 | -8.454E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.8 | mm | 0.0872 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings z4 to z7 of
  the wide and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- US8077397B2 prints the same three tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
