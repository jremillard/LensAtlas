# Projection lens, 14 elements, focal length 1

- lens: US7663806B2/example-5
- source: US7663806B2
- example: Table 5 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 59.7 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.943 from surface 1.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 59.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.582 | 1.109 | 1.491 / 57.6 | element 1, asphere |
| 2 | 19.821 | 2.063 | air | asphere |
| 3 | 7.261 | 0.45 | 1.773 / 49.6 | element 2 |
| 4 | 3.739 | 1.351 | air |  |
| 5 | 11.797 | 0.346 | 1.847 / 23.8 | element 3 |
| 6 | 2.772 | 2.164 | air |  |
| 7 | -5.088 | 0.26 | 1.623 / 58.2 | element 4 |
| 8 | 4.681 | 1.041 | 1.603 / 38 | element 5 |
| 9 | -6.559 | 3.811 | air |  |
| 10 | 526.068 | 0.336 | 1.847 / 23.8 | element 6 |
| 11 | -12.338 | 0.52 | air |  |
| 12 | infinity | 2.266 | air | stop |
| 13 | 3.668 | 0.976 | 1.699 / 30.1 | element 7 |
| 14 | -3.048 | 0.173 | 1.804 / 46.6 | element 8 |
| 15 | 2.165 | 1.188 | 1.497 / 81.6 | element 9 |
| 16 | -6.905 | 0.083 | air |  |
| 17 | -4.949 | 0.473 | 1.51 / 56.2 | element 10, asphere |
| 18 | -5.679 | 0.052 | air | asphere |
| 19 | 5.476 | 1.104 | 1.487 / 70.2 | element 11 |
| 20 | -5.154 | 0.173 | 1.847 / 23.8 | element 12 |
| 21 | 3.649 | 1.321 | 1.497 / 81.6 | element 13 |
| 22 | -5.425 | 0.052 | air |  |
| 23 | 7.613 | 1.125 | 1.497 / 81.6 | element 14 |
| 24 | -6.384 | 1.156 | air |  |
| 25 | infinity | 4.018 | 1.639 / 55.4 | glass block or cover glass |
| 26 | infinity | 0.191 | 1.487 / 70.2 | glass block or cover glass |
| 27 | infinity | 0.006521772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.272E-02 | 1.214E-03 | -2.824E-04 | -3.062E-05 | 1.095E-05 | -6.125E-07 | -4.189E-08 | 4.655E-09 | 2.309E-10 | -3.549E-11 |
| 2 | -3.798 | 1.402E-02 | 9.241E-04 | -3.445E-04 | 1.07E-06 | -1.085E-06 | -3.361E-07 | 7.771E-08 | 6.281E-09 | -2.58E-10 | -7.51E-11 |
| 17 | 0 | 0 | 3.105E-02 | -9.028E-03 | 7.487E-04 | 7.167E-03 | -4.956E-03 | 5.469E-04 | 2.853E-04 | 0 | 0 |
| 18 | 0 | 0 | 2.916E-02 | -1.722E-02 | 1.547E-02 | -8.427E-03 | 3.808E-03 | -1.863E-03 | 4.399E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The table was read by an AI from the text of the patent and traced before it was taken.
