# Zoom projection lens, 13 elements, 21.83 to 32.07 mm, f/1.85 to 2.63

- lens: US7576921B2/example-2
- source: US7576921B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.83 to 32.136
- f_number: 1.85 to 2.63
- half_field_deg: 29.5 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 21.83 to 32.07 mm at f/1.85 to 2.63,
with a half field of 29.5 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d10 | d12 | d15 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.83 | 2100 | 1.85 | 29.5 | 3.9 | 12.88 | 37 | 18.79 | 1.92 | 0.78 | 4.961017 |
| 2 | 26.004 | 2100 | not given | not given | 3.9 | 5.12 | 32.7 | 16.74 | 7.99 | 8.81 | 4.987063 |
| 3 | 31.98 | 2100 | 2.63 | 21 | 3.9 | 1.37 | 19.04 | 19.89 | 10.16 | 20.9 | 5.020524 |
| 4 | 21.945 | 1200 | not given | not given | 4.21 | 12.58 | 37 | 18.79 | 1.92 | 0.78 | 4.953068 |
| 5 | 21.907 | 9000 | not given | not given | 3.59 | 13.19 | 37 | 18.79 | 1.92 | 0.78 | 4.955194 |
| 6 | 32.136 | 1200 | not given | not given | 4.21 | 1.07 | 19.04 | 19.89 | 10.16 | 20.9 | 5.003491 |
| 7 | 32.069 | 9000 | not given | not given | 3.59 | 1.68 | 19.04 | 19.89 | 10.16 | 20.9 | 5.008046 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.398 | 3 | 1.805 / 25.4 | element 1 |
| 2 | 20.568 | 7.43 | air |  |
| 3 | 182.576 | 3.6 | 1.529 / 55.8 | element 2, asphere |
| 4 | 31.944 | 11.17 | air | asphere |
| 5 | -23.895 | 2 | 1.487 / 70.2 | element 3 |
| 6 | -88.669 | d6 | air |  |
| 7 | -38.717 | 4.03 | 1.834 / 37.1 | element 4 |
| 8 | -30.96 | d8 | air |  |
| 9 | 116.756 | 3.9 | 1.834 / 37.1 | element 5 |
| 10 | -184.486 | d10 | air |  |
| 11 | 42.683 | 4.65 | 1.567 / 42.8 | element 6 |
| 12 | -2453.112 | d12 | air |  |
| 13 | -158.031 | 2.53 | 1.583 / 59.3 | element 7, asphere |
| 14 | -62.096 | 1.44 | air | asphere |
| 15 | infinity | d15 | air |  |
| 16 | -66.083 | 1.1 | 1.834 / 37.1 | element 8 |
| 17 | 24.33 | 6.7 | 1.487 / 70.2 | element 9 |
| 18 | -25.658 | 1.71 | air |  |
| 19 | -20.756 | 1.4 | 1.806 / 33.2 | element 10 |
| 20 | 74.326 | 6.24 | 1.487 / 70.2 | element 11 |
| 21 | -34.883 | 0.5 | air |  |
| 22 | 161.145 | 9.18 | 1.496 / 81.5 | element 12 |
| 23 | -27.972 | d23 | air |  |
| 24 | 75.477 | 4.14 | 1.805 / 25.4 | element 13 |
| 25 | -1016.39 | 1.5 | air |  |
| 26 | infinity | 32.76 | 1.516 / 64.1 | glass block or cover glass |
| 27 | infinity | 5 | air |  |
| 28 | infinity | 21 | 1.672 / 32.2 | glass block or cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.603E-05 | -1.196E-07 | 3.811E-10 | -6.816E-13 | 5.882E-16 |
| 4 | -0.321 | 3.171E-05 | -1.32E-07 | 3.605E-10 | -5.625E-13 | 1.194E-16 |
| 13 | 0 | -4.233E-06 | 4.57E-09 | 2.119E-11 | 1.685E-13 | 1.603E-16 |
| 14 | 0 | -1.962E-06 | 8.354E-09 | -3.922E-12 | 3.91E-13 | -4.491E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.83 | mm | 0.11 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 31.98 | mm | 0.14 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of spaces names d9; it is the space behind surface 8.
- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 15 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
