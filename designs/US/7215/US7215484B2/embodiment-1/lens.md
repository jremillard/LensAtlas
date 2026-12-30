# Zoom lens, 8 elements, 8.14 to 22.93 mm

- lens: US7215484B2/embodiment-1
- source: US7215484B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 22.93
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 8.14 to 22.93 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | not given | not given | 15.505 | 7.016 | 4.307 | 0.62468 |
| 2 | 14.1 | not given | not given | 6.47 | 13.65 | 3.603 | 0.594203 |
| 3 | 22.93 | not given | not given | 1.908 | 22.801 | 2.1 | 0.579542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.079 | 0.95 | 1.883 / 40.8 | element 1 |
| 2 | 7.847 | 0.05 | 1.51313 / 53.9 | element 2 |
| 3 | 6.691 | 2.02 | air | asphere |
| 4 | 11.862 | 1.89 | 1.84666 / 23.8 | element 3 |
| 5 | 43.804 | d5 | air |  |
| 6 | 8.567 | 1.74 | 1.76802 / 49.2 | element 4, asphere |
| 7 | -32.146 | 0.45 | 1.60342 / 38 | element 5 |
| 8 | 5.047 | 2.34 | 1.72916 / 54.7 | element 6 |
| 9 | -44.729 | 0.26 | air |  |
| 10 | 10.109 | 0.55 | 1.71736 / 29.5 | element 7 |
| 11 | 4.431 | d11 | air |  |
| 12 | 29.514 | 2 | 1.525 / 56 | element 8, asphere |
| 13 | -23 | d13 | air | asphere |
| 14 | infinity | 0.39 | 1.5488 / 67 |  |
| 15 | infinity | 0.43 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.4582E-04 | -1.508E-06 | -2.5544E-07 | 2.5486E-09 | -5.7317E-11 | 2.5315E-13 |
| 6 | 0 | -3.3086E-04 | 2.0969E-06 | -7.697E-07 | 4.4874E-08 | -1.0185E-09 | -2.6867E-11 |
| 12 | 0 | -2.8379E-04 | -1.5739E-05 | -8.9194E-07 | -1.6144E-08 | 1.1044E-09 | -2.6867E-11 |
| 13 | 0 | -2.4299E-04 | 1.2696E-05 | -9.7334E-07 | 7.6427E-09 | -1.3462E-10 | -1.0706E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 22.93 | mm | 0.0917 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
