# Projection lens, 13 elements, focal length 1

- lens: US7529033B2/example-1
- source: US7529033B2
- example: Table 1 in text.md
- type: projection lens
- elements: 13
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
has 13 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 58.3 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 153.1 from surface 1.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 58.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.3977 | 1.705 | 1.491 / 57.6 | element 1, asphere |
| 2 | 40.5771 | 0.6089 | air | asphere |
| 3 | 16.0808 | 0.682 | 1.713 / 53.9 | element 2 |
| 4 | 7.5466 | 2.3112 | air |  |
| 5 | 16.4546 | 0.5359 | 1.713 / 53.9 | element 3 |
| 6 | 5.8436 | 3.0933 | air |  |
| 7 | -21.5908 | 0.4384 | 1.7725 / 49.6 | element 4 |
| 8 | 6.0353 | 2.8673 | 1.58144 / 40.7 | element 5 |
| 9 | -123.8353 | 15.2909 | air |  |
| 10 | infinity | 1.4614 | air |  |
| 11 | infinity | 0.9576 | air | stop |
| 12 | 3.6391 | 0.7324 | 1.84666 / 23.8 | element 6 |
| 13 | 11.6845 | 0.565 | air |  |
| 14 | -34.742 | 0.2436 | 1.804 / 46.6 | element 7 |
| 15 | 2.2889 | 1.8682 | 1.497 / 81.6 | element 8 |
| 16 | -5.3871 | 0.1703 | air |  |
| 17 | -4.7244 | 0.7306 | 1.51007 / 56.2 | element 9, asphere |
| 18 | -5.976 | 0.0928 | air | asphere |
| 19 | 1740.9289 | 1.373 | 1.48749 / 70.2 | element 10 |
| 20 | -3.0446 | 0.2436 | 1.8061 / 33.3 | element 11 |
| 21 | 4.7709 | 1.748 | 1.497 / 81.6 | element 12 |
| 22 | -5.3534 | 0.0731 | air |  |
| 23 | 16.119 | 1.945 | 1.497 / 81.6 | element 13 |
| 24 | -4.4593 | 6.5897 | air |  |
| 25 | infinity | 0.2558 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | 0.0006496065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 8.2863E-04 | 2.3512E-03 | -2.0399E-04 | -5.4961E-05 | 1.2158E-05 | -6.1068E-07 | -4.0457E-08 | 4.4062E-09 | -2.7728E-11 | -4.7533E-12 |
| 2 | -3.7978 | 1.3856E-03 | 1.823E-03 | -2.9573E-04 | 1.594E-05 | 3.2056E-08 | -4.5558E-07 | 6.3425E-08 | 2.1559E-09 | -7.6175E-10 | 3.261E-11 |
| 17 | 0 | 0 | 1.1539E-02 | -3.9525E-03 | 2.5277E-03 | 5.4562E-04 | -6.0454E-04 | 2.3535E-04 | -3.5351E-05 | 0 | 0 |
| 18 | 0 | 0 | 1.0175E-02 | -3.3576E-04 | 1.6595E-03 | -1.4731E-03 | 6.7849E-04 | 1.0855E-04 | -8.9259E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 10 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
