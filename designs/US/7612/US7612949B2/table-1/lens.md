# Zoom lens, 7 elements, 1 to 2.825 mm, f/2.88 to 5.63

- lens: US7612949B2/table-1
- source: US7612949B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.825
- f_number: 2.88 to 5.63
- half_field_deg: 32.33 to 11.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 7 elements
and 4 aspheric surfaces. The focal length is 1 to 2.825 mm at f/2.88 to 5.63, with a half field of
32.33 to 11.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 32.33 | 1.467 | 0.785 | 0.489 | 0.169142 |
| 2 | 1.632 | 3.83 | 20.015 | 0.731 | 1.563 | 0.419 | 0.168913 |
| 3 | 2.825 | 5.63 | 11.82 | 0.24 | 2.87 | 0.285 | 0.168673 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.071 | 1.883 / 40.8 | element 1 |
| 2 | 0.9913 | 0.013 | 1.5342 / 41.7 | element 2 |
| 3 | 0.9135 | 0.251 | air | asphere |
| 4 | 1.4689 | 0.157 | 1.92286 / 20.8 | element 3 |
| 5 | 3.3286 | d5 | air |  |
| 6 | infinity | 0.09 | air | stop |
| 7 | 0.9327 | 0.201 | 1.61881 / 63.9 | element 4, asphere |
| 8 | -2.3536 | 0.086 | air | asphere |
| 9 | 1.8722 | 0.336 | 1.834 / 37.3 | element 5 |
| 10 | -0.761 | 0.052 | 1.71736 / 29.5 | element 6 |
| 11 | 0.5695 | d11 | air |  |
| 12 | 7.14 | 0.201 | 1.77377 / 47.2 | element 7 |
| 13 | -2.4621 | d13 | air | asphere |
| 14 | infinity | 0.103 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.71398E-01 | 1.93059E-02 | -2.64773E-01 | 7.68007E-02 |
| 7 | 0 | -2.41569E-01 | -3.86951E-01 | 8.52781E-01 | -3.77382E+00 |
| 8 | 0 | 1.06028E-01 | -1.73016E-01 | 0 | 0 |
| 13 | 0 | 1.20524E-01 | -3.2664E-01 | 6.5005E-01 | -5.04031E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.17 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 1.632 | mm | 0.00653 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.17 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 2.825 | mm | 0.0113 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.17 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
