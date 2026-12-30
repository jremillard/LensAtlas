# Zoom lens, 6 elements, 1 to 2.8 mm

- lens: US7006300B2/embodiment-4
- source: US7006300B2
- example: Embodiment 4, tables 13 to 16 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 6
aspheric surfaces. The focal length is 1 to 2.8 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d10 | d14 |
|---|---|---|---|---|
| 1 | 1 | 1.437 | 0.619 | 0.149 |
| 2 | 2.8 | 0.144 | 2.372 | 0.149 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.7565 | 0.1282 | 1.5084 / 56.4 | element 1, asphere |
| 2 | 0.5757 | 0.1907 | air | asphere |
| 3 | 1.103 | 0.2202 | 1.845 / 40.3 | element 2 |
| 4 | 2.9951 | d4 | air |  |
| 5 | infinity | 0.0233 | air | stop |
| 6 | 0.7096 | 0.4623 | 1.5084 / 56.4 | element 3, asphere |
| 7 | -2.425 | 0.0282 | air | asphere |
| 8 | 4.396 | 0.3374 | 1.8448 / 40.9 | element 4 |
| 9 | -0.8838 | 0.258 | 1.7218 / 29 | element 5 |
| 10 | 0.7459 | d10 | air |  |
| 11 | 1.7696 | 0.3884 | 1.5084 / 56.4 | element 6, asphere |
| 12 | -2.1526 | 0.2051 | air | asphere |
| 13 | infinity | 0.1026 | 1.5168 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0003356 | -4.004E-02 | 1.599E-01 | -2.456E-01 | 1.704E-01 |
| 2 | -0.6902 | -1.829E-01 | 5.102E-01 | -1.739E+00 | 1.847E+00 |
| 6 | -0.001792 | 5.774E-03 | 1.035E+00 | -1.521E+00 | 1.917E+01 |
| 7 | -0.0001476 | 8.746E-01 | 1.223E+00 | 7.38E+00 | 4.614E+01 |
| 11 | 0.0001267 | 1.131E-01 | -6.876E-01 | 1.868E+00 | -1.156E+00 |
| 12 | -8.2e-06 | 4.163E-01 | -2.107E+00 | 5.005E+00 | -3.545E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4, tables 13 to 16 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.149 | mm | 0.006 | printed | Embodiment 4, tables 13 to 16 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.0112 | printed | Embodiment 4, tables 13 to 16 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.149 | mm | 0.0168 | printed | Embodiment 4, tables 13 to 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 at the wide-angle end. The patent prints the ratio of
  the two focal lengths, 2.80.
- The table was read by an AI from the text of the patent and traced before it was taken.
