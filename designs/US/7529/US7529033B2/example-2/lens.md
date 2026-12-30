# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-2
- source: US7529033B2
- example: Table 2 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 56.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 56.15 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 128.5 from surface 1.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 56.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.4481 | 1.5 | 1.491 / 57.6 | element 1, asphere |
| 2 | -830.0043 | 1.7938 | air | asphere |
| 3 | 13.5729 | 0.7168 | 1.83493 / 44.5 | element 2 |
| 4 | 6.4498 | 1.7778 | air |  |
| 5 | 13.0918 | 0.672 | 1.7729 / 50.7 | element 3 |
| 6 | 4.7915 | 2.813 | air |  |
| 7 | -11.9303 | 0.56 | 1.73731 / 54.3 | element 4 |
| 8 | 19.9722 | 0.5525 | air |  |
| 9 | -63.7237 | 0.4502 | 1.48749 / 70.2 | element 5 |
| 10 | 7.9236 | 3.5564 | 1.74073 / 28 | element 6 |
| 11 | -4.9776 | 0.4032 | 1.835 / 23.3 | element 7 |
| 12 | -39.303 | 6.8825 | air |  |
| 13 | 69.2531 | 0.5955 | 1.83496 / 23.3 | element 8 |
| 14 | -67.2962 | 11.9359 | air |  |
| 15 | infinity | 3.6218 | air |  |
| 16 | infinity | 3.933 | air | stop |
| 17 | 4.9323 | 1.6299 | 1.62982 / 35 | element 9 |
| 18 | -3.6153 | 0.3808 | 1.835 / 44.5 | element 10 |
| 19 | 5.2658 | 2.1335 | 1.497 / 81.6 | element 11 |
| 20 | -4.1121 | 0.0537 | air |  |
| 21 | -5.4522 | 0.7844 | 1.51007 / 56.2 | element 12, asphere |
| 22 | -7.1339 | 0.2966 | air | asphere |
| 23 | 36.1271 | 1.3441 | 1.48749 / 70.2 | element 13 |
| 24 | -3.4461 | 0.2352 | 1.835 / 44.3 | element 14 |
| 25 | 4.2232 | 1.3343 | 1.497 / 81.6 | element 15 |
| 26 | -34.1077 | 0.117 | air |  |
| 27 | 10.9568 | 1.9228 | 1.497 / 81.6 | element 16 |
| 28 | -4.2332 | 1.4179 | air |  |
| 29 | infinity | 4.9839 | 1.58913 / 61.1 | glass block or cover glass |
| 30 | infinity | 5.0063 | 1.5168 / 64.2 | glass block or cover glass |
| 31 | infinity | 0.0004997452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | -1.2921E-02 | 6.7589E-03 | -5.2319E-04 | -9.6044E-05 | 2.0035E-05 | -9.1115E-07 | -6.8598E-08 | 8.0377E-09 | -2.1356E-10 | 4.6056E-14 |
| 2 | -3.7978 | -1.3389E-02 | 6.0856E-03 | -4.5776E-04 | -6.2007E-06 | -1.3316E-06 | -6.2335E-07 | 1.4616E-07 | 4.876E-09 | -1.955E-09 | 8.4103E-11 |
| 21 | 0 | 0 | 6.9673E-03 | 9.4592E-04 | 5.0206E-05 | -3.7915E-05 | -5.0932E-05 | 2.119E-06 | 4.0202E-06 | 0 | 0 |
| 22 | 0 | 0 | 8.0342E-03 | 1.223E-03 | 2.3494E-04 | -7.2712E-05 | -3.3338E-05 | 3.7802E-06 | 5.7136E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 15 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
