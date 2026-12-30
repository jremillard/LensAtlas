# Projection lens, 13 elements, focal length 1

- lens: US7529033B2/example-10
- source: US7529033B2
- example: Table 10 in text.md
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
| 1 | -17.4036 | 1.7046 | 1.491 / 57.6 | element 1, asphere |
| 2 | 42.3622 | 0.6088 | air | asphere |
| 3 | 15.8305 | 0.6818 | 1.72933 / 55 | element 2 |
| 4 | 7.4788 | 2.265 | air |  |
| 5 | 16.0476 | 0.5357 | 1.74706 / 53.3 | element 3 |
| 6 | 5.8131 | 3.0564 | air |  |
| 7 | -22.3206 | 0.4383 | 1.8 / 48 | element 4 |
| 8 | 6.1448 | 2.8154 | 1.63 / 35 | element 5 |
| 9 | -156.36 | 14.8623 | air |  |
| 10 | infinity | 1.4611 | air |  |
| 11 | infinity | 0.7884 | air | stop |
| 12 | 3.6638 | 0.744 | 1.84666 / 23.8 | element 6 |
| 13 | 11.2312 | 0.5938 | air |  |
| 14 | -19.4262 | 0.2435 | 1.804 / 46.6 | element 7 |
| 15 | 2.4444 | 1.934 | 1.497 / 81.6 | element 8 |
| 16 | -4.364 | 0.0848 | air |  |
| 17 | -5.3607 | 0.6575 | 1.51007 / 56.2 | element 9, asphere |
| 18 | -7.1356 | 0.181 | air | asphere |
| 19 | -35.4288 | 1.2308 | 1.48749 / 70.2 | element 10 |
| 20 | -3.4104 | 0.2435 | 1.8061 / 33.3 | element 11 |
| 21 | 4.8418 | 1.7325 | 1.497 / 81.6 | element 12 |
| 22 | -5.4376 | 0.0731 | air |  |
| 23 | 16.3831 | 1.9634 | 1.497 / 81.6 | element 13 |
| 24 | -4.4049 | 6.5991 | air |  |
| 25 | infinity | 0.2557 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | -0.008136689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 7.7928E-04 | 2.3556E-03 | -2.0271E-04 | -5.5075E-05 | 1.2166E-05 | -6.1211E-07 | -4.0497E-08 | 4.422E-09 | -2.7481E-11 | -4.8156E-12 |
| 2 | -3.7978 | 1.3029E-03 | 1.8275E-03 | -2.9591E-04 | 1.598E-05 | 3.5869E-08 | -4.5605E-07 | 6.3546E-08 | 2.157E-09 | -7.6402E-10 | 3.2732E-11 |
| 17 | 0 | 0 | 7.5774E-03 | -2.3579E-03 | 1.5868E-03 | 7.4348E-04 | -5.1175E-04 | 1.1326E-04 | -3.7665E-06 | 0 | 0 |
| 18 | 0 | 0 | 9.362E-03 | -8.6489E-04 | 2.7134E-03 | -1.5879E-03 | 4.8444E-04 | 1.2481E-04 | -6.6366E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- The table of the aspheric terms names surfaces 19 and 20, but the stars in the lens table are at
  surfaces 17 and 18. Only with the terms at 17 and 18 the rays are sharp over the whole field.
- Surface 10 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
