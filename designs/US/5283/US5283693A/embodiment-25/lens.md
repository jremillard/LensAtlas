# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-25
- source: US5283693A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 16.128 | 8.55 | 36.53722 |
| 2 | 49.5 | 5.2 | not given | 7.66 | 18.529 | 36.53899 |
| 3 | 68 | 5.6 | not given | 1.5 | 32.239 | 36.544536 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -168.188 | 1.511 | 1.765 / 46.25 | element 1, asphere |
| 2 | 18.131 | 4.725 | air |  |
| 3 | 35.281 | 4.188 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 121.887 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 13.622 | 6.308 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -167.594 | 4.497 | air |  |
| 8 | -51.661 | 2.782 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 803.904 | d9 | air | asphere |
| 10 | 56.949 | 2 | 1.7552 / 27.51 | element 5 |
| 11 | 44.514 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.0127E-05 | -2.4652E-07 | 1.7313E-09 | -3.0533E-12 | -3.6014E-15 |
| 3 | 0 | -9.6557E-05 | 9.2171E-08 | -3.7945E-09 | -1.3683E-11 | -2.8629E-14 |
| 4 | 0 | -8.1902E-05 | 1.9514E-07 | -7.7028E-09 | 5.6473E-11 | -2.2745E-13 |
| 6 | 0 | -9.6658E-06 | -5.0974E-08 | 4.6954E-10 | -3.7076E-12 | 2.003E-14 |
| 8 | 0 | 5.5154E-05 | 5.431E-08 | -7.4035E-09 | -7.0122E-12 | -1.1835E-13 |
| 9 | 0 | 1.4378E-04 | 3.3249E-07 | 2.0221E-09 | -1.8426E-11 | -4.2005E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 25 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.5 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 31.239 for d9 of position 3 (also on the page), a misprint of 32.239: with
  32.239 the printed focal length of 68.0 follows and the image stays where it is.
