# Projection lens, 15 elements, focal length 1

- lens: US7529033B2/example-11
- source: US7529033B2
- example: Table 11 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 58.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 15 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 58.35 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 153.2 from surface 1.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 58.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.4162 | 1.7034 | 1.491 / 57.6 | element 1, asphere |
| 2 | 37.9557 | 1.095 | air | asphere |
| 3 | 24.1854 | 0.6814 | 1.75 / 53 | element 2 |
| 4 | 7.1878 | 2.6547 | air |  |
| 5 | 26.3292 | 0.5354 | 1.75 / 53 | element 3 |
| 6 | 5.7731 | 3.4424 | air |  |
| 7 | -11.2714 | 0.438 | 1.59292 / 61.4 | element 4 |
| 8 | 7.8123 | 5.0928 | 1.70127 / 29.9 | element 5 |
| 9 | -6.4037 | 0.3772 | 1.80001 / 25 | element 6 |
| 10 | -15.7842 | 16.1215 | air |  |
| 11 | infinity | 2.6768 | air |  |
| 12 | infinity | 2.8609 | air | stop |
| 13 | -4.1437 | 0.292 | 1.68901 / 57 | element 7 |
| 14 | -5.1274 | 0.073 | air |  |
| 15 | 4.6287 | 1.7266 | 1.61521 / 36.5 | element 8 |
| 16 | -4.3454 | 0.2433 | 1.804 / 46.6 | element 9 |
| 17 | 4.3454 | 1.7781 | 1.497 / 81.6 | element 10 |
| 18 | -4.3697 | 0.073 | air |  |
| 19 | -8.6698 | 0.657 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -14.9828 | 0.073 | air | asphere |
| 21 | 10.9545 | 1.7243 | 1.49521 / 65.2 | element 12 |
| 22 | -3.4274 | 0.2433 | 1.79999 / 43.4 | element 13 |
| 23 | 4.4042 | 1.4761 | 1.497 / 81.6 | element 14 |
| 24 | -16.7293 | 0.073 | air |  |
| 25 | 9.6024 | 1.798 | 1.497 / 81.6 | element 15 |
| 26 | -5.3697 | 6.5946 | air |  |
| 27 | infinity | 0.2555 | 1.5168 / 64.2 | glass block or cover glass |
| 28 | infinity | 0.006113275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.7239E-03 | 2.1611E-03 | -1.935E-04 | -5.4588E-05 | 1.2204E-05 | -6.1808E-07 | -4.0878E-08 | 4.4501E-09 | -2.694E-11 | -4.7943E-12 |
| 2 | -3.7978 | 2.0817E-03 | 1.7208E-03 | -3.0475E-04 | 1.5836E-05 | 6.6304E-08 | -4.5356E-07 | 6.424E-08 | 2.1858E-09 | -7.6997E-10 | 3.2688E-11 |
| 19 | 0 | 0 | 3.1361E-03 | -1.5439E-03 | 4.0962E-04 | 5.4306E-04 | -4.7113E-04 | 1.2148E-04 | -9.0366E-06 | 0 | 0 |
| 20 | 0 | 0 | 4.6555E-03 | -3.5912E-03 | 3.592E-03 | -1.6411E-03 | 2.3972E-04 | 4.1977E-05 | -1.3267E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 11 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
