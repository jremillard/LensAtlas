# Zoom lens, 6 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6721107B2/table-1
- source: US6721107B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 37.2 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 37.2 to
10.4 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.6 | 37.2 | 2.95 | 10.97 | 8.010668 |
| 2 | 50 | 7.9 | 23.5 | 2.95 | 5.27 | 28.024935 |
| 3 | 70 | 7.7 | 16.9 | 0.3 | 4.9 | 39.933763 |
| 4 | 105 | 11.1 | 11.6 | 0.3 | 2.9 | 69.075369 |
| 5 | 118 | 12.8 | 10.4 | 0.3 | 2.45 | 80.144773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.856 | 3.05 | 1.72916 / 54.7 | element 1 |
| 2 | -81.174 | d2 | air |  |
| 3 | 16.69 | 5.02 | 1.48749 / 70.2 | element 2 |
| 4 | -10.275 | 1.5 | 1.801 / 35 | element 3 |
| 5 | -68.124 | 0.25 | air |  |
| 6 | 51.374 | 3.1 | 1.7275 / 40.3 | element 4 |
| 7 | -16.848 | d7 | air | asphere |
| 8 | -79.908 | 2.57 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -25.802 | 4.59 | air |  |
| 10 | -9.951 | 1.4 | 1.804 / 46.6 | element 6 |
| 11 | -114.02 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 7.183E-05 | -2E-07 | 2.5E-09 |
| 8 | 0 | 7.15E-05 | -2.441E-07 | 9.119E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.99 | mm | 0.112 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.89 | mm | 0.16 | printed | lens table of Table 1 in text.md |
| f_4 | focal length | position 4 | 105 | mm | 0.42 | printed | lens table of Table 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 69.1 | mm | 0.276 | printed | lens table of Table 1 in text.md |
| f_5 | focal length | position 5 | 118 | mm | 0.472 | printed | lens table of Table 1 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 79.92 | mm | 0.32 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
