# Projection lens, 6 elements, 7.6 mm, f/3

- lens: US7885009B2/example-18
- source: US7885009B2
- example: Table 18 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.6
- f_number: 3
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 4 aspheric surfaces. The focal length is 7.6 mm at f/3, with a half field of 31.8
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 165 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.866 | 1 | 1.5163 / 64.1 | element 1 |
| 2 | 5.393 | 0.818 | air |  |
| 3 | 6.668 | 1 | 1.8061 / 40.9 | element 2, asphere |
| 4 | 3.422 | 2.504 | air | asphere |
| 5 | 9.852 | 5.009 | 1.6889 / 31.1 | element 3 |
| 6 | -9.629 | 0.059 | air |  |
| 7 | infinity | 2.2 | air | stop |
| 8 | infinity | 2.546 | air |  |
| 9 | -345.401 | 1.498 | 1.8467 / 23.8 | element 4 |
| 10 | 6.905 | 5.174 | 1.497 / 81.5 | element 5 |
| 11 | -8.813 | 4.381 | air |  |
| 12 | 34.603 | 3.124 | 1.864 / 40.6 | element 6, asphere |
| 13 | -25.189 | 2.499 | air | asphere |
| 14 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 15 | infinity | 2.1 | 1.5168 / 64.2 | glass block or cover glass |
| 16 | infinity | 0.009900139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 7.079E-04 | -3.4524E-05 | -2.2329E-05 | -8.4515E-06 | -2.633E-06 | -6.8978E-07 | -1.4229E-07 | -1.7318E-08 | -7.6115E-08 | 8.8888E-09 | 4.0078E-09 | 0 | 0 | 0 | 4.2661E-26 | 4.2661E-28 | 4.2661E-30 |
| 4 | -1 | 1.1337E-03 | 4.2847E-04 | 3.5354E-05 | -1.4238E-05 | -8.9885E-06 | -3.1622E-06 | -8.7759E-07 | -5.2167E-07 | -3.3457E-07 | 1.7491E-07 | 0 | 0 | 0 | 4.2661E-24 | 4.2661E-26 | 4.2661E-28 | 4.2661E-30 |
| 12 | -1 | -2.1563E-04 | -3.2194E-05 | -2.1313E-06 | -1.466E-07 | -9.9762E-09 | -1.4682E-10 | 1.9193E-10 | 6.0224E-11 | 7.7088E-12 | -5.7597E-12 | -5.3935E-12 | 3.1651E-12 | -2.2898E-13 | 0 | 0 | 0 | 0 |
| 13 | -1 | -2.0286E-04 | -8.3469E-06 | -1.8188E-06 | -2.2621E-07 | -2.3875E-08 | -2.483E-09 | -2.5615E-10 | -1.6115E-11 | 9.3212E-12 | 1.1361E-11 | 7.15E-12 | -3.9671E-12 | 5.1507E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6 | mm | 0.038 | printed | Table 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 7 and 8, and does not say which one is the stop. Used is
  surface 7, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
