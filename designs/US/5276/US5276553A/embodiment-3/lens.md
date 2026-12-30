# Zoom lens, 14 elements, 20.5998 to 33.9996 mm, f/2.89

- lens: US5276553A/embodiment-3
- source: US5276553A
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5998 to 33.9996
- f_number: 2.89
- half_field_deg: 46.4 to 32.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Ultra wide angle zoom lens". It has 14 elements
and 1 aspheric surface. The focal length is 20.5998 to 33.9996 mm at f/2.89, with a half field of
46.4 to 32.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d16 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.5998 | 2.89 | 46.4 | 16.9829 | 3.0032 | 3.7664 | 9.8752 | 39.0047 |
| 2 | 27.9997 | 2.89 | not given | 5.7705 | 3.0032 | 8.7597 | 4.8819 | 45.2461 |
| 3 | 33.9996 | 2.89 | 32.3 | 0.9513 | 3.0032 | 12.6401 | 1.0015 | 50.0964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.108 | 2.5 | 1.77279 / 49.4 | element 1 |
| 2 | 19.873 | 12 | air | asphere |
| 3 | -1416.27 | 2.2 | 1.84042 / 43.3 | element 2 |
| 4 | 69.782 | 3.5 | air |  |
| 5 | 48.748 | 5 | 1.80518 / 25.4 | element 3 |
| 6 | 183.473 | d6 | air |  |
| 7 | 52.816 | 1.2 | 1.80518 / 25.4 | element 4 |
| 8 | 24.589 | 5.5 | 1.6228 / 57 | element 5 |
| 9 | -68.445 | d9 | air |  |
| 10 | 34.746 | 3 | 1.713 / 53.9 | element 6 |
| 11 | 83.441 | d11 | air |  |
| 12 | -66.127 | 1.2 | 1.77279 / 49.4 | element 7 |
| 13 | 30.846 | 4 | 1.80518 / 25.4 | element 8 |
| 14 | -507.582 | 0.2 | air |  |
| 15 | 99.379 | 2 | 1.77279 / 49.4 | element 9 |
| 16 | 42.197 | d16 | air |  |
| 17 | 47.717 | 3.5 | 1.67003 / 47.1 | element 10 |
| 18 | -64.166 | 0.5 | air |  |
| 19 | -372.898 | 2 | 1.80384 / 33.9 | element 11 |
| 20 | 37.651 | 3 | air |  |
| 21 | -257.673 | 3 | 1.6935 / 53.7 | element 12 |
| 22 | -54.059 | 0.2 | air |  |
| 23 | 63.044 | 7.5 | 1.61272 / 58.5 | element 13 |
| 24 | -20.431 | 1.7 | 1.86074 / 23 | element 14 |
| 25 | -48.705 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 2 | -0.3 | 6.879E-03 | 4.017E-06 | 1.607E-09 | 1.675E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5998 | mm | 0.0824 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.0047 | mm | 0.02 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 27.9997 | mm | 0.112 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.2461 | mm | 0.02 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 33.9996 | mm | 0.136 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.0964 | mm | 0.02 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which K = 1 is a sphere; its K is reduced by 1 here.
- The surface with the aspheric terms also has a term with h^2 (0.006879), so its radius on the axis
  differs from the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The text puts the diaphragm between the second and the third lens group (surfaces 11 and 12),
  without a distance.
