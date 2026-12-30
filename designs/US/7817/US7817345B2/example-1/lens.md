# Zoom projection lens, 15 elements, 21.8 to 31.96 mm, f/1.85 to 2.65

- lens: US7817345B2/example-1
- source: US7817345B2
- example: Numerical Example 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.794 to 31.961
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
| 1 | 21.8 | 2100 | 1.85 | 29.2 | 3.4 | 31.87 | 25.31 | 1.92 | 0.7 | 4.911072 |
| 2 | 25.867 | 2100 | not given | not given | 3.4 | 20.11 | 23.4 | 7.61 | 8.68 | 4.908102 |
| 3 | 31.9 | 2100 | 2.65 | 20.9 | 3.4 | 7.35 | 14.29 | 22.16 | 16 | 4.931756 |
| 4 | 21.794 | 1200 | not given | not given | 4.27 | 31.01 | 25.31 | 1.92 | 0.7 | 4.909738 |
| 5 | 21.822 | 8700 | not given | not given | 2.5 | 32.78 | 25.31 | 1.92 | 0.7 | 4.906068 |
| 6 | 31.949 | 1200 | not given | not given | 4.27 | 6.48 | 14.29 | 22.16 | 16 | 4.933939 |
| 7 | 31.961 | 8700 | not given | not given | 2.5 | 8.25 | 14.29 | 22.16 | 16 | 4.926069 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.139 | 2 | 1.805 / 25.4 | element 1 |
| 2 | 20.639 | 6.23 | air |  |
| 3 | 70.343 | 3.2 | 1.529 / 55.8 | element 2, asphere |
| 4 | 27.417 | 12.41 | air | asphere |
| 5 | -24.445 | 1.7 | 1.487 / 70.2 | element 3 |
| 6 | 320.652 | 5.45 | 1.8 / 34.9 | element 4 |
| 7 | -46.628 | d7 | air |  |
| 8 | -47.281 | 2.85 | 1.834 / 37.1 | element 5 |
| 9 | -40.415 | d9 | air |  |
| 10 | 52.358 | 5.2 | 1.834 / 37.1 | element 6 |
| 11 | -669.376 | d11 | air |  |
| 12 | 169.454 | 4.8 | 1.487 / 70.2 | element 7 |
| 13 | -27.165 | 1.2 | 1.806 / 33.2 | element 8 |
| 14 | -173.752 | 1.94 | air |  |
| 15 | -44.559 | 2.65 | 1.805 / 25.4 | element 9 |
| 16 | -32.271 | 0.5 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -81.13 | 1.2 | 1.8 / 34.9 | element 10 |
| 19 | 22.436 | 7.3 | 1.589 / 61.1 | element 11 |
| 20 | -34.006 | 1.8 | air |  |
| 21 | -22.432 | 1.3 | 1.8 / 34.9 | element 12 |
| 22 | 66.267 | 6.1 | 1.487 / 70.2 | element 13 |
| 23 | -38.768 | 1.22 | air |  |
| 24 | 143.991 | 8.9 | 1.496 / 81.5 | element 14 |
| 25 | -30.799 | d25 | air |  |
| 26 | 84.252 | 3.85 | 1.805 / 25.4 | element 15 |
| 27 | -290.436 | 1.3 | air |  |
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
| f_1 | focal length | position 1 | 21.8 | mm | 0.0872 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.128 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings z4 to z7 of
  the wide and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- US8077397B2 prints the same three tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
