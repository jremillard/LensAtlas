# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-12
- source: US7529033B2
- example: Table 12 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 6 aspheric surfaces. The focal length is 1, with a half field of 55.9 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.7 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 55.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.5126 | 1.1673 | 1.491 / 57.6 | element 1, asphere |
| 2 | 42.1144 | 1.3938 | air | asphere |
| 3 | -27.3283 | 0.8886 | 1.491 / 57.6 | element 2, asphere |
| 4 | 193.4947 | 1.7157 | air | asphere |
| 5 | 22.1926 | 0.5575 | 1.79516 / 48.5 | element 3 |
| 6 | 4.6686 | 2.3604 | air |  |
| 7 | -12.9856 | 0.4704 | 1.65866 / 58.6 | element 4 |
| 8 | 4.4421 | 3.6537 | 1.71028 / 29.5 | element 5 |
| 9 | -4.4421 | 0.392 | 1.83499 / 23.3 | element 6 |
| 10 | 234.6581 | 14.943 | air |  |
| 11 | 14.6919 | 0.8576 | 1.84666 / 23.8 | element 7 |
| 12 | 231.6613 | 2.6134 | air |  |
| 13 | infinity | 2.9419 | air | stop |
| 14 | -6.8793 | 0.2091 | 1.79627 / 48.4 | element 8 |
| 15 | -83.296 | 0.0607 | air |  |
| 16 | 4.2134 | 1.4901 | 1.61636 / 36.4 | element 9 |
| 17 | -3.6409 | 0.2091 | 1.79999 / 48 | element 10 |
| 18 | 3.9031 | 1.5754 | 1.497 / 81.6 | element 11 |
| 19 | -3.9031 | 0.0523 | air |  |
| 20 | -6.8795 | 0.4705 | 1.51007 / 56.2 | element 12, asphere |
| 21 | -14.5104 | 0.0533 | air | asphere |
| 22 | 8.7287 | 1.6983 | 1.497 / 81.6 | element 13 |
| 23 | -2.8562 | 0.2265 | 1.8 / 45.1 | element 14 |
| 24 | 4.6797 | 1.438 | 1.48749 / 70.2 | element 15 |
| 25 | -9.1852 | 0.0523 | air |  |
| 26 | 10.064 | 1.7419 | 1.497 / 81.6 | element 16 |
| 27 | -5.0926 | 3.8504 | air |  |
| 28 | infinity | 7.0214 | 1.5168 / 64.2 | glass block or cover glass |
| 29 | infinity | 0.01320001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 3.022E-03 | 2.9115E-03 | -2.8024E-04 | -7.5767E-05 | 1.8215E-05 | -9.8768E-07 | -7.027E-08 | 8.0884E-09 | -4.0506E-11 | -1.0257E-11 |
| 2 | -3.7978 | 2.4579E-03 | 1.9516E-03 | -3.8784E-04 | 2.2987E-05 | 1.8277E-07 | -7.1215E-07 | 1.098E-07 | 3.9677E-09 | -1.5013E-09 | 6.6263E-11 |
| 3 | 0 | 0 | 8.5666E-04 | 0 | -1.6275E-06 | 0 | -7.4709E-08 | 0 | 1.0756E-09 | 0 | 0 |
| 4 | 0 | 0 | 2.1021E-03 | 0 | -4.4386E-05 | 0 | 1.7894E-06 | 0 | -1.9742E-08 | 0 | 0 |
| 20 | 0 | 0 | 4.4614E-03 | -2.0676E-03 | 6.0634E-04 | 8.0381E-04 | -7.4068E-04 | 2.0879E-04 | -1.3576E-05 | 0 | 0 |
| 21 | 0 | 0 | 5.8016E-03 | -4.8E-03 | 4.8221E-03 | -2.3864E-03 | 3.9535E-04 | 7.024E-05 | -2.4608E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
