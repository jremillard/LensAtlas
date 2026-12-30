# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-8
- source: US7529033B2
- example: Table 8 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 56.65
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 56.65 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 117.3 from surface 1.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 56.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.9479 | 1.5043 | 1.491 / 57.6 | element 1, asphere |
| 2 | -143.5173 | 0.9019 | air | asphere |
| 3 | 14.8408 | 0.7414 | 1.81832 / 46.2 | element 2 |
| 4 | 7.1727 | 1.9735 | air |  |
| 5 | 12.8489 | 0.6951 | 1.72853 / 55.1 | element 3 |
| 6 | 5.3232 | 3.0547 | air |  |
| 7 | -21.9161 | 0.5792 | 1.73106 / 54.9 | element 4 |
| 8 | 12.6237 | 0.8274 | air |  |
| 9 | -223.0992 | 0.4657 | 1.497 / 81.6 | element 5 |
| 10 | 6.8417 | 3.939 | 1.72633 / 28.7 | element 6 |
| 11 | -5.4829 | 0.417 | 1.835 / 24.3 | element 7 |
| 12 | 766.9188 | 10.3171 | air |  |
| 13 | 118.0204 | 0.589 | 1.835 / 23.2 | element 8 |
| 14 | -47.7368 | 9.3642 | air |  |
| 15 | infinity | 3.7462 | air |  |
| 16 | infinity | 4.1727 | air | stop |
| 17 | 6.2028 | 1.7209 | 1.62876 / 35.1 | element 9 |
| 18 | -3.373 | 0.3939 | 1.83165 / 44.8 | element 10 |
| 19 | 7.4541 | 2.2467 | 1.497 / 81.6 | element 11 |
| 20 | -4.1101 | 0.0463 | air |  |
| 21 | -5.7603 | 0.6896 | 1.491 / 57.6 | element 12, asphere |
| 22 | -7.4208 | 0.0463 | air | asphere |
| 23 | 47.5111 | 1.3731 | 1.48749 / 70.2 | element 13 |
| 24 | -4.0378 | 0.2433 | 1.835 / 44.2 | element 14 |
| 25 | 4.653 | 1.4213 | 1.497 / 81.6 | element 15 |
| 26 | -29.0261 | 0.0693 | air |  |
| 27 | 9.9565 | 1.8847 | 1.497 / 81.6 | element 16 |
| 28 | -5.0192 | 1.4661 | air |  |
| 29 | infinity | 5.5605 | 1.58913 / 61.1 | glass block or cover glass |
| 30 | infinity | 5.1551 | 1.5168 / 64.2 | glass block or cover glass |
| 31 | infinity | 8.49292e-05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | -1.2026E-02 | 6.1795E-03 | -4.6454E-04 | -8.0983E-05 | 1.6384E-05 | -7.1913E-07 | -5.2512E-08 | 5.9154E-09 | -1.5244E-10 | 2.2113E-13 |
| 2 | -3.7978 | -1.2351E-02 | 5.4717E-03 | -3.9816E-04 | -5.2274E-06 | -1.0954E-06 | -4.9235E-07 | 1.1163E-07 | 3.6095E-09 | -1.3941E-09 | 5.7875E-11 |
| 21 | 0 | 1.0284E-03 | 6.4218E-03 | -3.4386E-04 | 2.2526E-04 | -6.531E-07 | -4.1874E-05 | -1.4716E-06 | 2.2435E-06 | 0 | 0 |
| 22 | 0 | 1.2902E-03 | 6.3164E-03 | 9.1654E-04 | -1.9185E-04 | 2.0473E-06 | -1.2633E-07 | 2.3841E-06 | -9.6755E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- Surface 15 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
