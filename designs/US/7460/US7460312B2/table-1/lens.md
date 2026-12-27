# Zoom lens, 8 elements, 7.5 to 21.4 mm

- lens: US7460312B2/table-1
- source: US7460312B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 8 elements and 7 aspheric
surfaces. The focal length is 7.5 to 21.4 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 7.5 | not given | not given | 15.73 | 6.32 | 0.575767 |
| 2 | 12.5 | not given | not given | 7.33 | 11.15 | 0.579776 |
| 3 | 21.4 | not given | not given | 2.1 | 19.76 | 0.573706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 7.002 | 2.77 | air |  |
| 3 | -872.134 | 1 | 1.69007 / 53 | element 2, asphere |
| 4 | 17.275 | 1.19 | air | asphere |
| 5 | 11.565 | 2.12 | 1.83291 / 24.1 | element 3, asphere |
| 6 | 25.784 | d6 | air | asphere |
| 7 | 7.087 | 2.59 | 1.618 / 63.4 | element 4, asphere |
| 8 | -16.228 | 0.1 | air | asphere |
| 9 | 10.944 | 1.97 | 1.804 / 46.6 | element 5 |
| 10 | -7.357 | 1 | 1.801 / 35 | element 6 |
| 11 | 4.328 | d11 | air |  |
| 12 | 37.979 | 2.43 | 1.688 / 55.8 | element 7, asphere |
| 13 | -15.04 | 1.17 | 1.84666 / 23.8 | element 8 |
| 14 | -20.805 | 2.13 | air |  |
| 15 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.51 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.1755E-04 | 2.0551E-06 | 1.375E-07 |
| 4 | 0 | -6.3487E-04 | 1.5213E-05 | -3.8971E-07 |
| 5 | 0 | -2.1071E-04 | 1.1963E-05 | -2.0084E-07 |
| 6 | 0 | -4.4152E-05 | 8.496E-06 | 6.022E-08 |
| 7 | 0 | -5.4722E-04 | -3.1157E-06 | -1.239E-06 |
| 8 | 0 | 8.203E-05 | -7.6017E-06 | -9.2353E-07 |
| 12 | 0 | -1.3263E-06 | 2.5113E-07 | -1.6452E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.00625 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0107 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 0.575767), `bf_2` (calculated 0.579776), `bf_3` (calculated 0.573706). The patent
  means something else, or the number was misread.
