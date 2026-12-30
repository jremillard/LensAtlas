# Zoom lens, 6 elements, 6.25 to 17.19 mm

- lens: US7164539B2/embodiment-1-lens-table-2
- source: US7164539B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 17.19
- f_number: not given
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 6.25 to 17.19 mm, with a half field of 5 degrees. The table
gives 3 positions.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 6.25 | not given | 5 | 16.92 | 6.48 |
| 2 | 8.75 | not given | not given | 10.75 | 9.01 |
| 3 | 17.19 | not given | not given | 3.17 | 17.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.0733 | 1.1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 5.9571 | 2.54 | air | asphere |
| 3 | 9.0359 | 2.26 | 1.92286 / 20.9 | element 2 |
| 4 | 14.7655 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.8956 | 3.17 | 1.717 / 47.9 | element 3 |
| 7 | -5.8956 | 0.56 | 1.68893 / 31.1 | element 4 |
| 8 | 7.9636 | 0.6 | air |  |
| 9 | 6.1999 | 1.6 | 1.50842 / 56.4 | element 5, asphere |
| 10 | 8.654 | d10 | air | asphere |
| 11 | 43.7522 | 1.7 | 1.50842 / 56.4 | element 6 |
| 12 | -24.008 | 3.77 | air |  |
| 13 | infinity | 1.05 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3749884 | 5.0159342E-05 | 1.0619328E-03 | -2.6998621E-04 | -8.3456041E-06 | 9.0602175E-06 | 1.9285283E-07 | -2.8113909E-07 |
| 2 | 0.0817313 | -1.0580695E-04 | 1.2426657E-03 | -4.5354506E-04 | 1.1998946E-05 | 8.2313079E-06 | 3.3808902E-07 | -2.0364604E-07 |
| 9 | -1.3169545 | 0 | 3.6962868E-04 | 0 | -5.5289783E-05 | 0 | -8.5590972E-06 | 0 |
| 10 | -6.8409111 | 0 | 3.7110017E-03 | 0 | -3.6394132E-05 | 0 | -6.1539337E-06 | 0 |

| surface | A10 |
|---|---|
| 1 | 2.1932867E-08 |
| 2 | -1.0298839E-08 |
| 9 | -2.9548417E-08 |
| 10 | -2.3096338E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
