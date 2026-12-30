# Zoom lens, 7 elements, 8.06 to 22.88 mm, f/1.86 to 2.99

- lens: US7474472B2/example-6
- source: US7474472B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.06 to 22.88
- f_number: 1.86 to 2.99
- half_field_deg: 31.07 to 10.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 5 aspheric surfaces. The focal length is 8.06 to 22.88 mm at f/1.86 to
2.99. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 8.06 | 1.86 | 31.07 | 16.66 | 7.78 | 1.87 | 2.27 |
| 2 | 12.46 | 2.17 | 19.695 | 7.71 | 7.73 | 4.02 | 3.11 |
| 3 | 22.88 | 2.99 | 10.74 | 1.1 | 15.29 | 9.1 | 1.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.142 | 0.9 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 8.767 | 2 | 2.0017 / 20.64 | element 2 |
| 3 | 12.214 | d3 | air |  |
| 4 | 11.533 | 2.27 | 1.7432 / 49.34 | element 3, asphere |
| 5 | 40.855 | 0.55 | 1.84666 / 23.78 | element 4 |
| 6 | 7.068 | 3.3 | 1.883 / 40.76 | element 5 |
| 7 | -115.072 | 0 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 12.459 | 2 | 1.6935 / 53.21 | element 6, asphere |
| 10 | 30.922 | d10 | air | asphere |
| 11 | -14.299 | 1 | 1.68893 / 31.07 | element 7 |
| 12 | -18.793 | d12 | air | asphere |
| 13 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.054 | 1.56906E-05 | -1.29413E-06 | 8.45917E-08 | -2.6646E-09 | 3.93437E-11 | -2.22233E-13 |
| 4 | 1.054 | -1.58746E-04 | -3.45221E-06 | 8.56173E-08 | -1.87648E-09 | 0 | 0 |
| 9 | -1.904 | -4.66723E-04 | -1.21485E-05 | -5.97308E-07 | 0 | 0 | 0 |
| 10 | 0 | -7.04701E-04 | -2.17479E-05 | 2.58483E-08 | 0 | 0 | 0 |
| 12 | 0 | 9.63721E-04 | -3.46884E-06 | 2.58483E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.06 | mm | 0.0322 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12.46 | mm | 0.0498 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 22.88 | mm | 0.0915 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
