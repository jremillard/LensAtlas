# Zoom lens, 6 elements, 4.5 to 14.8 mm, f/2.8 to 5.2

- lens: US6982834B2/embodiment-1
- source: US6982834B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 14.8
- f_number: 2.8 to 5.2
- half_field_deg: 37.4 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Wide-angle zoom lens including at least one
aspheric lens surface". It has 6 elements and 6 aspheric surfaces. The focal length is 4.5 to 14.8
mm at f/2.8 to 5.2, with a half field of 37.4 to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 37.4 | 16.93 | 5.18 | 0.019223 |
| 2 | 7.8 | not given | not given | 8.38 | 9.5 | 0.031171 |
| 3 | 14.8 | 5.2 | 12.4 | 3.02 | 18.4 | 0.087808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.8152 | 1.22 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 4.9692 | 2.59 | air | asphere |
| 3 | 9.277 | 2.33 | 1.92286 / 18.9 | element 2 |
| 4 | 17.4383 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.4254 | 3.76 | 1.713 / 53.8 | element 3 |
| 7 | -51.9426 | 0.7 | 1.84666 / 23.8 | element 4 |
| 8 | 4.4522 | 0.11 | air |  |
| 9 | 4.2683 | 2.06 | 1.68893 / 31.1 | element 5, asphere |
| 10 | 20.9393 | d10 | air | asphere |
| 11 | 12.7985 | 1.66 | 1.56865 / 58.6 | element 6, asphere |
| 12 | -189.6443 | 3.12 | air | asphere |
| 13 | infinity | 1 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5588 | 7.2761E-04 | 1.1606E-03 | -3.6642E-04 | -1.8795E-05 | 2.6232E-05 | -4.9511E-06 | 3.9258E-07 |
| 2 | -3.54 | 2.8736E-04 | 5.1903E-03 | -9.6874E-04 | -7.6141E-06 | 2.2983E-05 | 1.0817E-07 | -6.4849E-07 |
| 9 | -2.78 | 0 | 3.7223E-03 | 0 | -1.1003E-04 | 0 | 1.4793E-06 | 0 |
| 10 | -1.49331 | 0 | 1.8897E-03 | 0 | 6.1424E-05 | 0 | -1.1559E-07 | 0 |
| 11 | -0.30812 | -2.8747E-04 | 4.4261E-04 | -5.8351E-05 | 5.9957E-05 | -4.7091E-07 | -6.0427E-07 | 4.9554E-09 |
| 12 | -1.14868 | 1.2958E-03 | -3.6363E-04 | 2.99E-04 | 2.967E-06 | -8.5937E-07 | 2.0894E-06 | 4.2969E-08 |

| surface | A10 |
|---|---|
| 1 | -1.1526E-08 |
| 2 | 5.3594E-08 |
| 9 | -3.3948E-07 |
| 10 | -2.4368E-07 |
| 11 | 4.4525E-08 |
| 12 | -4.8841E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 14.8 | mm | 0.0592 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
