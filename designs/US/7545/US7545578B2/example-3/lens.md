# Zoom projection lens, 12 elements, 16.7 to 24.72 mm, f/1.95 to 2.54

- lens: US7545578B2/example-3
- source: US7545578B2
- example: Numerical Example 3 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 16.7 to 24.72
- f_number: 1.95 to 2.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.7 to 24.72 mm at f/1.95 to 2.54.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d6 | d8 | d10 | d13 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.7 | 2100 | 1.95 | 2.5 | 17.06 | 42.74 | 2.74 | 0.6 | 10.13097 |
| 2 | 24.72 | 2100 | 2.54 | 3.25 | 0.7 | 27.32 | 12.28 | 22.08 | 10.12619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.67 | 1.9 | 1.7495 / 35.3 | element 1 |
| 2 | 18.15 | 6.53 | air |  |
| 3 | 60 | 2.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 25.02 | 9.64 | air | asphere |
| 5 | -23.05 | 1.5 | 1.60311 / 60.6 | element 3 |
| 6 | 61.26 | d6 | air |  |
| 7 | 113.97 | 6.79 | 1.60342 / 38 | element 4 |
| 8 | -30.87 | d8 | air |  |
| 9 | 105.54 | 3.13 | 1.7725 / 49.6 | element 5 |
| 10 | -185.06 | d10 | air |  |
| 11 | 39.55 | 3.47 | 1.5168 / 64.2 | element 6 |
| 12 | 458.65 | 17.82 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 116.12 | 1 | 1.834 / 37.2 | element 7 |
| 15 | 22.36 | 5.34 | 1.48749 / 70.2 | element 8 |
| 16 | -35.57 | 2.47 | air |  |
| 17 | -22.27 | 1.1 | 1.834 / 37.2 | element 9 |
| 18 | 37.93 | 5.03 | 1.48749 / 70.2 | element 10 |
| 19 | -44.66 | 0.2 | air |  |
| 20 | 78.17 | 7.68 | 1.48749 / 70.2 | element 11 |
| 21 | -25.67 | d21 | air |  |
| 22 | 84.14 | 2.96 | 1.80518 / 25.4 | element 12 |
| 23 | -255.33 | 1 | air |  |
| 24 | infinity | 28 | 1.51633 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.80518 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.8653 | 2.493E-05 | -1.058E-07 | 5.033E-10 | -1.175E-12 | 1.325E-15 |
| 4 | -4.329 | 3.906E-05 | -2.308E-07 | 8.147E-10 | -2.078E-12 | 1.095E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.7 | mm | 0.0668 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 24.72 | mm | 0.0989 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not given.
- The object distance is the one of the row "Screen" in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
