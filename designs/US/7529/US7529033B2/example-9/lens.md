# Projection lens, 15 elements, focal length 1

- lens: US7529033B2/example-9
- source: US7529033B2
- example: Table 9 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 58.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 15 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 58.3 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 153.2 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 58.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.3733 | 1.7026 | 1.491 / 57.6 | element 1, asphere |
| 2 | 73.5863 | 0.5842 | air | asphere |
| 3 | 17.2813 | 0.681 | 1.72657 / 55.2 | element 2 |
| 4 | 7.3851 | 2.2682 | air |  |
| 5 | 18.4189 | 0.5351 | 1.75 / 53 | element 3 |
| 6 | 5.9519 | 2.7435 | air |  |
| 7 | -26.4853 | 0.4378 | 1.8 / 48 | element 4 |
| 8 | 6.4624 | 1.3149 | 1.64507 / 33.9 | element 5 |
| 9 | 15.5706 | 11.451 | air |  |
| 10 | 36.5447 | 0.9897 | 1.65724 / 33.1 | element 6 |
| 11 | -23.2883 | 9.7291 | air |  |
| 12 | infinity | 3.162 | air |  |
| 13 | infinity | 2.6245 | air | stop |
| 14 | -5.2141 | 0.2919 | 1.8 / 48 | element 7 |
| 15 | -8.0116 | 0.073 | air |  |
| 16 | 4.3639 | 1.5641 | 1.60172 / 37.8 | element 8 |
| 17 | -4.3433 | 0.2432 | 1.8 / 48 | element 9 |
| 18 | 4.3433 | 1.5796 | 1.497 / 81.6 | element 10 |
| 19 | -4.4504 | 0.073 | air |  |
| 20 | -8.6169 | 0.6567 | 1.51007 / 56.2 | element 11, asphere |
| 21 | -14.726 | 0.073 | air | asphere |
| 22 | 12.3332 | 1.5806 | 1.49 / 65.4 | element 12 |
| 23 | -3.4258 | 0.2432 | 1.8 / 43.4 | element 13 |
| 24 | 4.3433 | 1.5084 | 1.497 / 81.6 | element 14 |
| 25 | -10.6556 | 0.073 | air |  |
| 26 | 8.6473 | 1.7195 | 1.497 / 81.6 | element 15 |
| 27 | -5.7003 | 6.5915 | air |  |
| 28 | infinity | 0.2554 | 1.5168 / 64.2 | glass block or cover glass |
| 29 | infinity | 0.01178937 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.3776E-03 | 2.2566E-03 | -1.9726E-04 | -5.5056E-05 | 1.2228E-05 | -6.1995E-07 | -4.0983E-08 | 4.4729E-09 | -2.6928E-11 | -4.8228E-12 |
| 2 | -3.7978 | 2.2315E-03 | 1.7317E-03 | -3.038E-04 | 1.6022E-05 | 7.589E-08 | -4.5472E-07 | 6.4476E-08 | 2.191E-09 | -7.7418E-10 | 3.2799E-11 |
| 20 | 0 | 0 | 3.15E-03 | -1.4734E-03 | 4.4925E-04 | 5.4372E-04 | -4.7357E-04 | 1.2263E-04 | -8.4044E-06 | 0 | 0 |
| 21 | 0 | 0 | 4.8895E-03 | -3.5057E-03 | 3.5894E-03 | -1.636E-03 | 2.4538E-04 | 4.3317E-05 | -1.3315E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 12 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
