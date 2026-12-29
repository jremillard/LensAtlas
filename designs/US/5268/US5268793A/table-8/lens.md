# Zoom lens, 10 elements, 52.2 to 5.5 mm

- lens: US5268793A/table-8
- source: US5268793A
- example: Table 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.2 to 5.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and one aspheric surface. The focal length is 52.2 to 5.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.2 | not given | not given | 23.464 | 1.5 | 8.7 | 1.5 | 4.747872 |
| 2 | 33 | not given | not given | 18.595 | 6.369 | 3.069 | 7.131 | 4.749198 |
| 3 | 5.5 | not given | not given | 1 | 23.963 | 6.026 | 4.174 | 4.747424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.447 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 28.472 | 5.1 | 1.6968 / 56.47 | element 2 |
| 3 | 3410.292 | 0.1 | air |  |
| 4 | 24.782 | 3 | 1.6968 / 56.47 | element 3 |
| 5 | 45.006 | d5 | air |  |
| 6 | 44.568 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 6.385 | 3 | air |  |
| 8 | -51.731 | 0.9 | 1.7725 / 49.77 | element 5 |
| 9 | 32.401 | 1 | air |  |
| 10 | 10.734 | 2 | 1.8335 / 21 | element 6 |
| 11 | 15.76 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.676 | 3.8 | 1.60311 / 60.74 | element 7 |
| 14 | 48.155 | 0.1 | air |  |
| 15 | 11.233 | 3.2 | 1.7725 / 49.77 | element 8 |
| 16 | 28.935 | 1 | air |  |
| 17 | -2789.789 | 0.9 | 1.80518 / 25.43 | element 9 |
| 18 | 8.788 | 1 | air |  |
| 19 | 8.695 | 3 | 1.713 / 53.93 | element 10 |
| 20 | 3328.895 | d20 | air | asphere |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | -0.9 | 4.485E-04 | 8.7324E-06 | -6.6098E-07 | 3.3684E-08 | -6.0241E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.2 | mm | 0.209 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 5.5 | mm | 0.051 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
