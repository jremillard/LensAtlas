# Zoom lens, 7 elements, 8.12 to 23.02 mm

- lens: US7460312B2/table-7
- source: US7460312B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 23.02
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 7 elements and 5 aspheric
surfaces. The focal length is 8.12 to 23.02 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | not given | not given | 15.56 | 5.52 | 3.09 | 0.587711 |
| 2 | 13.7 | not given | not given | 7.47 | 11.76 | 2.2 | 0.579795 |
| 3 | 23.02 | not given | not given | 2.39 | 20.48 | 1.31 | 0.56309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -730.05 | 0.7 | 1.883 / 40.8 | element 1 |
| 2 | 8.246 | 2 | air |  |
| 3 | 19.896 | 1.85 | 1.83291 / 24.1 | element 2, asphere |
| 4 | -197.743 | d4 | air | asphere |
| 5 | 6.67 | 1.85 | 1.58636 / 60.9 | element 3, asphere |
| 6 | -22.738 | 0.1 | air | asphere |
| 7 | 8.909 | 1.66 | 1.7725 / 49.6 | element 4 |
| 8 | -14.324 | 1.44 | 1.8061 / 33.3 | element 5 |
| 9 | 4.142 | d9 | air |  |
| 10 | 35.862 | 2.4 | 1.688 / 55.8 | element 6, asphere |
| 11 | -13.998 | 0.9 | 1.6727 / 32.1 | element 7 |
| 12 | -22.118 | d12 | air |  |
| 13 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.51 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.1458E-05 | 2.043E-07 | 6.1933E-08 |
| 4 | 0 | -1.8095E-04 | -6.7584E-09 | 3.9165E-08 |
| 5 | 0 | -4.1348E-04 | 7.8463E-06 | -9.5203E-07 |
| 6 | 0 | 1.1547E-04 | 7.61E-06 | -6.7718E-07 |
| 10 | 0 | -1.094E-04 | 4.3541E-06 | -7.6808E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 13.7 | mm | 0.0548 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00685 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.02 | mm | 0.0921 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0115 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 0.579795), `bf_3` (calculated 0.56309). The patent means something else, or the number
  was misread.
