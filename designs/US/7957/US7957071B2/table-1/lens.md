# Zoom lens, 7 elements, 5 to 20.04 mm, f/2.6 to 6.1

- lens: US7957071B2/table-1
- source: US7957071B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 20.04
- f_number: 2.6 to 6.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Focus adjustment method of zoom lens system". It
has 7 elements and 6 aspheric surfaces. The focal length is 5 to 20.04 mm at f/2.6 to 6.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.6 | not given | 17.02 | 4.17 | 2.43 | 0.587966 |
| 2 | 9.8 | 3.7 | not given | 7.06 | 9.83 | 2.09 | 0.589322 |
| 3 | 20.04 | 6.1 | not given | 1.83 | 20.87 | 1.2 | 0.589927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.312 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 7.598 | 3.38 | air |  |
| 3 | 73.041 | 0.8 | 1.54358 / 55.7 | element 2, asphere |
| 4 | 20.704 | 0.1 | air | asphere |
| 5 | 18.876 | 1.4 | 1.92286 / 18.9 | element 3 |
| 6 | 50.96 | d6 | air |  |
| 7 | 6.688 | 2.1 | 1.497 / 81.6 | element 4, asphere |
| 8 | -15.776 | 0.1 | air | asphere |
| 9 | 5.62 | 1.8 | 1.757 / 47.8 | element 5 |
| 10 | -14.18 | 0.9 | 1.8061 / 33.3 | element 6 |
| 11 | 3.484 | d11 | air |  |
| 12 | 33.208 | 2 | 1.54358 / 55.7 | element 7, asphere |
| 13 | -11.311 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -1.2295E-03 | 4.8935E-05 | -6.0367E-07 |
| 4 | -1 | -1.3418E-03 | 5.2036E-05 | -7.6764E-07 |
| 7 | -1 | 1.3222E-05 | 1.3088E-05 | -1.2846E-06 |
| 8 | -1 | 1.2167E-04 | 1.4282E-05 | -1.5874E-06 |
| 12 | -1 | -8.4756E-05 | 4.8311E-05 | -4.4751E-07 |
| 13 | -1 | 2.4053E-04 | 3.4834E-05 | 8.0658E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 20.04 | mm | 0.0802 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.01 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
