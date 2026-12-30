# Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65

- lens: US7817345B2/example-2
- source: US7817345B2
- example: Numerical Example 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.795 to 31.963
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

| position | focal length | object distance | F-number | half field (deg) | d7 | d9 | d11 | d17 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.8 | 2100 | 1.85 | 29.2 | 3.47 | 31.81 | 25.25 | 1.89 | 0.7 | 4.889864 |
| 2 | 25.87 | 2100 | not given | not given | 3.47 | 20.09 | 23.25 | 7.74 | 8.58 | 4.881578 |
| 3 | 31.9 | 2100 | 2.65 | 20.9 | 3.47 | 7.36 | 14.24 | 22.18 | 15.86 | 4.905726 |
| 4 | 21.795 | 1200 | not given | not given | 4.26 | 31.02 | 25.25 | 1.89 | 0.7 | 4.892204 |
| 5 | 21.822 | 8700 | not given | not given | 2.64 | 32.64 | 25.25 | 1.89 | 0.7 | 4.888585 |
| 6 | 31.953 | 1200 | not given | not given | 4.26 | 6.57 | 14.24 | 22.18 | 15.86 | 4.910745 |
| 7 | 31.963 | 8700 | not given | not given | 2.64 | 8.19 | 14.24 | 22.18 | 15.86 | 4.902984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.964 | 2 | 1.805 / 25.4 | element 1 |
| 2 | 20.625 | 6.39 | air |  |
| 3 | 70.343 | 3.2 | 1.529 / 55.8 | element 2, asphere |
| 4 | 27.417 | 12.33 | air | asphere |
| 5 | -24.762 | 1.7 | 1.487 / 70.2 | element 3 |
| 6 | 268.348 | 5.58 | 1.8 / 34.9 | element 4 |
| 7 | -48.704 | d7 | air |  |
| 8 | -49.535 | 3.09 | 1.834 / 37.1 | element 5 |
| 9 | -41.449 | d9 | air |  |
| 10 | 51.526 | 5.09 | 1.834 / 37.1 | element 6 |
| 11 | -1038.197 | d11 | air |  |
| 12 | 101.164 | 4.92 | 1.487 / 70.2 | element 7 |
| 13 | -29.19 | 1.2 | 1.806 / 33.2 | element 8 |
| 14 | -591.118 | 2.05 | air |  |
| 15 | -49.409 | 2.8 | 1.805 / 25.4 | element 9 |
| 16 | -33.951 | 0.5 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -81.2 | 1.2 | 1.8 / 34.9 | element 10 |
| 19 | 22.137 | 7.21 | 1.589 / 61.1 | element 11 |
| 20 | -35.93 | 1.93 | air |  |
| 21 | -22.287 | 1.3 | 1.8 / 34.9 | element 12 |
| 22 | 69.202 | 6.18 | 1.487 / 70.2 | element 13 |
| 23 | -37.236 | 0.61 | air |  |
| 24 | 137.58 | 8.77 | 1.496 / 81.5 | element 14 |
| 25 | -30.718 | d25 | air |  |
| 26 | 88.953 | 3.85 | 1.805 / 25.4 | element 15 |
| 27 | -229.28 | 1.3 | air |  |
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
| f_1 | focal length | position 1 | 21.8 | mm | 0.0872 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings z4 to z7 of
  the wide and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- US8077397B2 prints the same three tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
