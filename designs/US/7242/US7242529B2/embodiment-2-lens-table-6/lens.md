# Zoom lens, 10 elements, 6.49 to 18.49 mm

- lens: US7242529B2/embodiment-2-lens-table-6
- source: US7242529B2
- example: Embodiment 2 lens table 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.49
- f_number: not given
- half_field_deg: 30.2 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 10 elements and 3 aspheric surfaces. The focal length is 6.49 to 18.49 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d13 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | 30.2 | 0.5 | 12.24 | 5.49 | 3.22 | 0.561995 |
| 2 | 10.95 | not given | 17.7 | 6.16 | 6.58 | 3.76 | 4.95 | 0.561095 |
| 3 | 18.49 | not given | 10.6 | 11.04 | 1.7 | 1.88 | 6.83 | 0.53603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.221 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 9.706 | 2.37 | air |  |
| 3 | infinity | 4.82 | 1.90366 / 28.3 |  |
| 4 | infinity | 4.82 | 1.90366 / 28.3 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 22.077 | 1.86 | 1.7725 / 49.6 | element 2 |
| 7 | -22.077 | d7 | air |  |
| 8 | -20.437 | 0.5 | 1.7432 / 49.3 | element 3 |
| 9 | 6.493 | 1.32 | 1.84666 / 23.8 | element 4 |
| 10 | 13.734 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop |
| 12 | 11.316 | 0.98 | 1.58913 / 61.2 | element 5 |
| 13 | 24.118 | d13 | air |  |
| 14 | 10.005 | 2.01 | 1.70154 / 41.2 | element 6 |
| 15 | -89.484 | 0.2 | air |  |
| 16 | 7.603 | 2.81 | 1.48749 / 70.2 | element 7 |
| 17 | -12.596 | 0.5 | 1.84666 / 23.8 | element 8 |
| 18 | 8.576 | 0.6 | air |  |
| 19 | 7.464 | 3.24 | 1.5247 / 56 | element 9, conic |
| 20 | 5.808 | d20 | air | asphere |
| 21 | -10.214 | 2.18 | 1.5247 / 56 | element 10, asphere |
| 22 | -5.77 | 0.2 | air | asphere |
| 23 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -0.028742 | 0 | 0 | 0 | 0 |
| 20 | 0 | 2.0015E-03 | 8.0313E-05 | -2.1351E-06 | 1.8651E-07 |
| 21 | 6.9717 | -3.8668E-04 | 1.1494E-04 | 1.0948E-06 | -2.6828E-07 |
| 22 | 0.7941 | 3.0321E-04 | 9.8154E-05 | -1.5922E-06 | -7.0176E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 2 lens table 6 in text.md |
| f_2 | focal length | position 2 | 10.95 | mm | 0.0438 | printed | lens table of Embodiment 2 lens table 6 in text.md |
| f_3 | focal length | position 3 | 18.49 | mm | 0.074 | printed | lens table of Embodiment 2 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
