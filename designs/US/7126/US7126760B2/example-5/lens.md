# Zoom lens, 15 elements, 4.625 to 45.035 mm, f/1.664 to 2.838

- lens: US7126760B2/example-5
- source: US7126760B2
- example: Example 5, table 13 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.625 to 45.035
- f_number: 1.664 to 2.838
- half_field_deg: 34.736 to 3.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Image stabilizing zoom
lens". It has 15 elements and 6 aspheric surfaces. The focal length is 4.625 to 45.035 mm at f/1.664
to 2.838, with a half field of 34.736 to 3.78 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.625 | 1.664 | 34.736 | 1 | 35 | 12.4 | 2 | 3.293447 |
| 2 | 26.75 | 2.473 | 6.364 | 28.305 | 7.695 | 8.778 | 5.622 | 3.333395 |
| 3 | 45.035 | 2.838 | 3.78 | 32.8 | 3.2 | 9.803 | 4.597 | 3.332608 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 50.297 | 7.75 | 1.49699 / 81.6 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 71.09 | 4.9 | 1.806 / 40.7 | element 3 |
| 5 | 700 | 0.2 | air |  |
| 6 | 44.207 | 5.3 | 1.83499 / 42.7 | element 4 |
| 7 | 132.372 | d7 | air |  |
| 8 | 132.372 | 1 | 1.83499 / 42.7 | element 5 |
| 9 | 10.133 | 6 | air |  |
| 10 | -21.153 | 1.35 | 1.60602 / 57.4 | element 6, asphere |
| 11 | 21.153 | 1.35 | air | asphere |
| 12 | 26.017 | 3.6 | 1.84665 / 23.8 | element 7 |
| 13 | -26.017 | 1 | 1.83401 / 37.2 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 24.174 | 3 | 1.5145 / 63.1 | element 9, asphere |
| 17 | -24.174 | 0.8 | air | asphere |
| 18 | infinity | 1.05 | 1.80518 / 25.4 | element 10 |
| 19 | 60 | 3.5 | air |  |
| 20 | -22.996 | 1 | 1.6968 / 55.6 | element 11 |
| 21 | 22.996 | 1.8 | 1.84665 / 23.8 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | 28.183 | 3 | 1.48749 / 70.4 | element 13 |
| 24 | -28.183 | 1 | 1.84665 / 23.8 | element 14 |
| 25 | 54.088 | 1 | air |  |
| 26 | 14.98 | 4.5 | 1.5145 / 63.1 | element 15, asphere |
| 27 | -14.98 | d27 | air | asphere |
| 28 | infinity | 20 | 1.58913 / 61.2 | plate |
| 29 | infinity | 3 | 1.51633 / 64.1 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0.107025 | 2.40793E-05 | 5.26515E-08 | -8.58714E-10 |
| 11 | 0.107025 | -2.40793E-05 | -5.26515E-08 | 8.58714E-10 |
| 16 | -0.21328 | -1.44295E-05 | -3.80519E-09 | 0 |
| 17 | -0.21328 | 1.44295E-05 | 3.80519E-09 | 0 |
| 26 | -1.39591 | -3.0445E-05 | 8.31026E-08 | 0 |
| 27 | -1.39591 | 3.0445E-05 | -8.31026E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.625 | mm | 0.0185 | printed | Example 5, table 13 in text.md |
| f_3 | focal length | position 3 | 45.035 | mm | 0.18 | printed | Example 5, table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 32.951; the table gives 26.75, the image stays in place, and
  the printed field angle 12.728 degrees fits 26.75 too. So the printed value is taken as an error.
- The table was read by an AI from the text of the patent and traced before it was taken.
