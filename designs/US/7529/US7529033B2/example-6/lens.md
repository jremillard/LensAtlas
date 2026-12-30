# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-6
- source: US7529033B2
- example: Table 6 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 55.95
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 6 aspheric surfaces. The focal length is 1, with a half field of 55.95 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.5 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 55.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.1039 | 1.2198 | 1.491 / 57.6 | element 1, asphere |
| 2 | 85.5906 | 0.8451 | air | asphere |
| 3 | -79.8216 | 1.0422 | 1.491 / 57.6 | element 2, asphere |
| 4 | 19.0678 | 2.0412 | air | asphere |
| 5 | 26.9718 | 0.5037 | 1.7725 / 49.6 | element 3 |
| 6 | 4.8343 | 2.6876 | air |  |
| 7 | -13.8067 | 0.4186 | 1.6516 / 58.5 | element 4 |
| 8 | 4.9627 | 3.7483 | 1.71736 / 29.5 | element 5 |
| 9 | -4.9627 | 0.3908 | 1.84666 / 23.8 | element 6 |
| 10 | 175.7698 | 15.5071 | air |  |
| 11 | 11.7014 | 0.8486 | 1.84666 / 23.8 | element 7 |
| 12 | 45.5942 | 2.6054 | air |  |
| 13 | infinity | 2.8087 | air | stop |
| 14 | -6.0977 | 0.2084 | 1.804 / 46.6 | element 8 |
| 15 | -93.7189 | 0.0602 | air |  |
| 16 | 4.2878 | 1.4627 | 1.62588 / 35.7 | element 9 |
| 17 | -3.7012 | 0.2084 | 1.804 / 46.6 | element 10 |
| 18 | 3.9304 | 1.5719 | 1.497 / 81.6 | element 11 |
| 19 | -3.9304 | 0.0521 | air |  |
| 20 | -7.2098 | 0.469 | 1.51007 / 56.2 | element 12, asphere |
| 21 | -12.3295 | 0.0532 | air | asphere |
| 22 | 8.1741 | 1.7478 | 1.497 / 81.6 | element 13 |
| 23 | -2.8475 | 0.2258 | 1.804 / 46.6 | element 14 |
| 24 | 4.8476 | 1.4281 | 1.48749 / 70.2 | element 15 |
| 25 | -8.9835 | 0.0521 | air |  |
| 26 | 10.2377 | 1.7093 | 1.497 / 81.6 | element 16 |
| 27 | -5.1518 | 3.8803 | air |  |
| 28 | infinity | 6.9999 | 1.5168 / 64.2 | glass block or cover glass |
| 29 | infinity | 0.01116409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 3.136E-03 | 2.7864E-03 | -2.9486E-04 | -7.6745E-05 | 1.8707E-05 | -9.9307E-07 | -7.2267E-08 | 7.9574E-09 | -3.7207E-11 | -9.3699E-12 |
| 2 | -3.7978 | 3.8604E-03 | 1.9327E-03 | -3.9889E-04 | 2.3207E-05 | 1.7131E-07 | -7.3029E-07 | 1.1252E-07 | 4.1783E-09 | -1.5325E-09 | 6.6826E-11 |
| 3 | 0 | 0 | 9.9258E-04 | -1.699E-05 | -6.372E-06 | -2.0749E-07 | -2.3344E-08 | 5.8675E-09 | 1.3467E-09 | -6.3125E-12 | -7.8494E-12 |
| 4 | 0 | 0 | 1.6247E-03 | -7.927E-05 | -9.1718E-06 | 3.3653E-07 | 6.5887E-07 | -5.7725E-08 | 3.1191E-09 | -4.31E-10 | -1.1033E-11 |
| 20 | 0 | 0 | 3.4336E-03 | -2.3125E-03 | 8.145E-04 | 8.1957E-04 | -7.5724E-04 | 2.0872E-04 | -1.5193E-05 | 0 | 0 |
| 21 | 0 | 0 | 4.6538E-03 | -5.0003E-03 | 4.9602E-03 | -2.3705E-03 | 3.9652E-04 | 6.2337E-05 | -2.5079E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
