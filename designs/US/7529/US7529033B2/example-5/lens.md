# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-5
- source: US7529033B2
- example: Table 5 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 56.05
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 56.05 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.5 from surface 1.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 56.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.0424 | 1.1598 | 1.491 / 57.6 | element 1, asphere |
| 2 | -43.3808 | 1.2223 | air | asphere |
| 3 | 13.4797 | 0.7264 | 1.835 / 29.2 | element 2 |
| 4 | 6.4375 | 1.5377 | air |  |
| 5 | 11.1153 | 0.681 | 1.713 / 53.9 | element 3 |
| 6 | 4.8376 | 2.278 | air |  |
| 7 | -64.6361 | 0.5675 | 1.74865 / 53.1 | element 4 |
| 8 | 10.3649 | 0.7685 | air |  |
| 9 | -98.1907 | 0.4557 | 1.56592 / 62.5 | element 5 |
| 10 | 4.2282 | 3.6845 | 1.66068 / 32.8 | element 6 |
| 11 | -4.4278 | 0.4086 | 1.8 / 29.4 | element 7 |
| 12 | 40.5244 | 6.9846 | air |  |
| 13 | 47.1824 | 0.5226 | 1.84666 / 23.8 | element 8 |
| 14 | -35.0059 | 8.0155 | air |  |
| 15 | infinity | 2.7938 | air |  |
| 16 | infinity | 3.1208 | air | stop |
| 17 | 5.611 | 1.5362 | 1.59978 / 38 | element 9 |
| 18 | -2.7198 | 0.3859 | 1.79997 / 48 | element 10 |
| 19 | 6.0112 | 1.8481 | 1.48999 / 65.4 | element 11 |
| 20 | -3.3655 | 0.0524 | air |  |
| 21 | -4.1183 | 0.5081 | 1.491 / 57.6 | element 12, asphere |
| 22 | -5.6815 | 0.052 | air | asphere |
| 23 | -246.8363 | 1.321 | 1.48749 / 70.2 | element 13 |
| 24 | -2.7519 | 0.2384 | 1.8 / 43.1 | element 14 |
| 25 | 4.5246 | 1.4102 | 1.497 / 81.6 | element 15 |
| 26 | -9.9213 | 0.0523 | air |  |
| 27 | 11.3833 | 1.8121 | 1.497 / 81.6 | element 16 |
| 28 | -4.5102 | 3.8581 | air |  |
| 29 | infinity | 7.037 | 1.5168 / 64.2 | glass block or cover glass |
| 30 | infinity | 0.002638125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | -6.2163E-03 | 5.6388E-03 | -4.7367E-04 | -8.6526E-05 | 1.8593E-05 | -8.3563E-07 | -6.3065E-08 | 6.9428E-09 | -1.9871E-10 | 3.4507E-12 |
| 2 | -3.7978 | -7.6026E-03 | 5.3017E-03 | -4.678E-04 | -4.2871E-06 | -8.2118E-07 | -5.3219E-07 | 1.3171E-07 | 3.8996E-09 | -1.7726E-09 | 7.7991E-11 |
| 21 | 0 | 0 | 1.7564E-02 | -1.3958E-03 | 2.4114E-04 | -1.0392E-05 | -1.1566E-04 | -1.1849E-05 | 1.6492E-05 | 0 | 0 |
| 22 | 0 | 0 | 1.5726E-02 | 1.6372E-04 | -3.3644E-04 | -1.7879E-05 | 1.9937E-05 | -3.6708E-05 | 1.0565E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 15 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
