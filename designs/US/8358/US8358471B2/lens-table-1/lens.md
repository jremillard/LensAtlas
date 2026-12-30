# Zoom lens, 8 elements, 5.72 to 38.27 mm, f/3.57 to 5.95

- lens: US8358471B2/lens-table-1
- source: US8358471B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.72 to 38.27
- f_number: 3.57 to 5.95
- half_field_deg: 34.975 to 5.965
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image pickup device
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.72 to 38.27 mm
at f/3.57 to 5.95, with a half field of 34.975 to 5.965 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.72 | 3.57 | 34.975 | 0.88 | 13.8 | 5.71 | 2.04 | 0.440196 |
| 2 | 14.8 | 4.74 | 15.125 | 6.96 | 5.04 | 8.29 | 4.31 | 0.428427 |
| 3 | 38.27 | 5.95 | 5.965 | 14.91 | 0.76 | 14.07 | 1.99 | 0.377509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.214 | 0.6 | 2.00069 / 25.5 | element 1 |
| 2 | 12.32 | 2.55 | 1.8042 / 46.5 | element 2 |
| 3 | 768.9 | d3 | air |  |
| 4 | -26.427 | 1 | 1.8047 / 40.9 | element 3, asphere |
| 5 | 4.754 | 1.03 | air | asphere |
| 6 | 6.592 | 1.35 | 1.94595 / 18 | element 4 |
| 7 | 11.409 | d7 | air |  |
| 8 | 4.658 | 1.33 | 1.58913 / 61 | element 5, asphere |
| 9 | -16.578 | 0.1 | air | asphere |
| 10 | 4.987 | 1.18 | 1.6935 / 53.3 | element 6 |
| 11 | -30.616 | 0.4 | 1.8061 / 33.3 | element 7 |
| 12 | 2.985 | d12 | air |  |
| 13 | 11.298 | 1.8 | 1.5147 / 63.8 | element 8, asphere |
| 14 | -97.18 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 15.6162 | 3.00667E-05 | 1.70519E-05 | -4.65906E-07 | 6.2678E-09 |
| 5 | -1.81813 | 1.52043E-03 | 2.4696E-06 | 1.57961E-06 | -4.73432E-08 |
| 8 | -1 | 2.32462E-04 | -5.29122E-06 | 0 | 0 |
| 9 | 0 | 2.97814E-04 | 0 | 0 | 0 |
| 13 | 0 | -9.31562E-04 | 9.66587E-05 | -6.62536E-06 | 1.10546E-07 |
| 14 | 0 | -1.39882E-03 | 1.15129E-04 | -7.83441E-06 | 1.4085E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.72 | mm | 0.0229 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 14.8 | mm | 0.0592 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 38.27 | mm | 0.153 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
