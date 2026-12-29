# Zoom lens, 8 elements, 40.1 to 5.3 mm

- lens: US5268793A/embodiment-6
- source: US5268793A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 5.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 22.167 | 1.4 | 6.5 | 1.7 | 4.819889 |
| 2 | 25 | not given | not given | 16.704 | 6.864 | 2.736 | 5.464 | 4.819965 |
| 3 | 5.3 | not given | not given | 1.2 | 22.367 | 5.836 | 2.364 | 4.820023 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.839 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 16.052 | 1 | air |  |
| 3 | 17.635 | 3.7 | 1.7725 / 49.77 | element 2 |
| 4 | 412.745 | d4 | air |  |
| 5 | -75.466 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 5.795 | 2.4 | air |  |
| 7 | 15.566 | 1.9 | 1.8335 / 21 | element 4, asphere |
| 8 | 28.154 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 12.563 | 2.7 | 1.7725 / 49.77 | element 5 |
| 11 | 352.623 | 0.1 | air |  |
| 12 | 10.451 | 2.7 | 1.713 / 53.93 | element 6 |
| 13 | 16.305 | 0.8 | air |  |
| 14 | 454.188 | 1.1 | 1.8335 / 21 | element 7 |
| 15 | 11.123 | 0.9 | air |  |
| 16 | 15.178 | 2.4 | 1.64 / 58.61 | element 8 |
| 17 | -28.847 | d17 | air | asphere |
| 18 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.7349E-04 | 6.6979E-06 | -4.6715E-08 | 1.4142E-09 |
| 17 | 0 | 4.2905E-04 | 3.8602E-07 | 5.4619E-07 | -1.9667E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
