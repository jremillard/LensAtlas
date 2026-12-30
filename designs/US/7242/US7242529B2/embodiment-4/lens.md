# Zoom lens, 11 elements, 6.49 mm

- lens: US7242529B2/embodiment-4
- source: US7242529B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49
- f_number: not given
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 5 aspheric surfaces. The focal length is 6.49 mm, with a half field of 30.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | 30.2 | 0.5 | 11.07 | 4.66 | 4.12 | 0.790703 |
| 2 | not given | not given | not given | 5.05 | 6.52 | 2.86 | 5.91 | 0.789827 |
| 3 | not given | not given | not given | 9.57 | 2 | 1.87 | 6.91 | 0.776202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.272 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 9.756 | 2.08 | air |  |
| 3 | infinity | 4.8 | 2.0033 / 28.3 |  |
| 4 | infinity | 4.8 | 2.0033 / 28.3 |  |
| 5 | infinity | 0.25 | air |  |
| 6 | 18.711 | 2.2 | 1.72 / 50.2 | element 2, asphere |
| 7 | -16.235 | d7 | air |  |
| 8 | 49.004 | 0.55 | 1.51633 / 64.1 | element 3 |
| 9 | 14.294 | 0.89 | air |  |
| 10 | -15.084 | 0.55 | 1.7725 / 49.6 | element 4 |
| 11 | 7.718 | 1.37 | 1.84666 / 23.8 | element 5 |
| 12 | 24.681 | d12 | air |  |
| 13 | infinity | 0.85 | air | stop |
| 14 | 9.394 | 1.05 | 1.7432 / 49.3 | element 6, asphere |
| 15 | 16.706 | d15 | air |  |
| 16 | 10.243 | 2.19 | 1.61272 / 58.7 | element 7 |
| 17 | -31.854 | 0.2 | air |  |
| 18 | 6.872 | 2.82 | 1.48749 / 70.2 | element 8 |
| 19 | -15.275 | 0.55 | 1.84666 / 23.8 | element 9 |
| 20 | 8.646 | 1.74 | air |  |
| 21 | 34.317 | 1.2 | 1.5247 / 56 | element 10 |
| 22 | 10.296 | d22 | air | asphere |
| 23 | -27.308 | 1.93 | 1.5247 / 56 | element 11, asphere |
| 24 | -8.473 | 0.65 | air | asphere |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.2 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.72705 | -6.9361e-05 | -1.127e-07 | -9.6052e-10 |  |
| 14 | -0.37643 | -5.0352e-05 | 4.982e-08 | -2.7115e-08 |  |
| 22 | 6.3105 | 0.0015612 | 2.0632e-05 | 2.5957e-06 | -2.6209e-07 |
| 23 | -5 | -0.00029351 | -2.8128e-05 | 5.7462e-07 |  |
| 24 | -5 | -0.0015212 |  |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The text prints f = 11.17 and 17.94 mm for positions 2 and 3. These are the values of Example 3;
  the lens itself has 10.94 and 18.49 mm there, as Examples 5 and 6 of the same patent do. The
  printed values are left out, with the image angles that go with them (35.8 and 21.4 degrees for
  2ω).
