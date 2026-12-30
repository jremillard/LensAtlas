# Projection zoom lens, 13 elements, 28.82 to 34.43 mm, f/1.8 to 2

- lens: US7151636B2/embodiment-2
- source: US7151636B2
- example: Numerical embodiment 2 in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 34.43
- f_number: 1.8 to 2
- half_field_deg: 23.45 to 19.95
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 13
elements and 1 aspheric surface. The focal length is 28.82 to 34.43 mm at f/1.8 to 2, with a half
field of 23.45 to 19.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d14 | d17 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.82 | 1.8 | 23.45 | 4.86 | 8.34 | 1.85 | 8.57 | 0.5 | 6.031708 |
| 2 | 31.27 | not given | not given | 3.37 | 5.82 | 3.68 | 8.38 | 2.87 | 6.036783 |
| 3 | 34.43 | 2 | 19.95 | 1.87 | 2.5 | 5.8 | 7.95 | 6 | 6.038963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1000 | 3.12 | 1.77583 / 44.6 | element 1 |
| 2 | -75.204 | 0.3 | 1.5716 / 13.5 | element 2 |
| 3 | -52.577 | 0.15 | air | asphere |
| 4 | 95.547 | 1.5 | 1.72355 / 52.7 | element 3 |
| 5 | 22.798 | 5.43 | air |  |
| 6 | -47.47 | 1.5 | 1.83007 / 37.9 | element 4 |
| 7 | 143.093 | d7 | air |  |
| 8 | -466.401 | 2.77 | 1.82288 / 39.2 | element 5 |
| 9 | -49.985 | 0.15 | air |  |
| 10 | 32.665 | 1.5 | 1.487 / 70.4 | element 6 |
| 11 | 22.659 | 3.2 | 1.83364 / 34 | element 7 |
| 12 | 53.494 | d12 | air |  |
| 13 | 25.138 | 3.72 | 1.487 / 70.4 | element 8 |
| 14 | -177.5 | d14 | air |  |
| 15 | infinity | 2.04 | air | stop |
| 16 | 104.736 | 1.5 | 1.66301 / 30.9 | element 9 |
| 17 | 19.977 | d17 | air |  |
| 18 | -13.506 | 1.5 | 1.79814 / 28.5 | element 10 |
| 19 | 82.46 | 6.03 | 1.59085 / 61.9 | element 11 |
| 20 | -19.28 | 0.52 | air |  |
| 21 | -2066.276 | 5.05 | 1.78 / 50 | element 12 |
| 22 | -32.904 | d22 | air |  |
| 23 | 66.123 | 4.5 | 1.80841 / 42.1 | element 13 |
| 24 | -132.913 | 1.82 | air |  |
| 25 | infinity | 41.5 | 1.62299 / 58.2 | plate |
| 26 | infinity | 2.6 | 1.51633 / 64.1 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -9.785724 | 1.117266E-06 | 2.767939E-09 | -1.361241E-11 | 2.009707E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | Numerical embodiment 2 in text.md |
| f_2 | focal length | position 2 | 31.27 | mm | 0.125 | printed | Numerical embodiment 2 in text.md |
| f_3 | focal length | position 3 | 34.43 | mm | 0.138 | printed | Numerical embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The layers of index 1.57 to 1.60 with an Abbe number near 13 are a resin with tiny ITO particles
  (indium tin oxide), which corrects the color.
- The table was read by an AI from the text of the patent and traced before it was taken.
