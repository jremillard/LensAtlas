# Zoom lens, 9 elements, 7.823 to 31.181 mm, f/2.8 to 4.28

- lens: US7283310B2/example-4
- source: US7283310B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.823 to 31.181
- f_number: 2.8 to 4.28
- half_field_deg: 30.41 to 7.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 9 elements and 3 aspheric surfaces. The focal length is 7.823 to 31.181 mm at f/2.8 to 4.28,
with a half field of 30.41 to 7.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 7.823 | 2.8 | 30.41 | 0.8 | 19.1 | 8.45 | 1.94 |
| 2 | 15.672 | 3.28 | 15.32 | 10.32 | 8.7 | 10.63 | 3.58 |
| 3 | 31.181 | 4.28 | 7.89 | 16.18 | 1.81 | 17.69 | 4.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.729 | 3.3 | 1.48749 / 70.23 | element 1 |
| 2 | -195211.986 | d2 | air |  |
| 3 | 62.315 | 0.85 | 1.883 / 40.76 | element 2 |
| 4 | 8.171 | 2 | air |  |
| 5 | 11064.958 | 0.8 | 1.72916 / 54.68 | element 3 |
| 6 | 16.294 | 1.15 | air |  |
| 7 | 13.261 | 2.2 | 1.84666 / 23.78 | element 4 |
| 8 | 54.781 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 11.449 | 2.4 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -24.146 | 0.1 | air | asphere |
| 12 | 5.5 | 2.6 | 1.48749 / 70.23 | element 6 |
| 13 | 18.893 | 0.01 | 1.56384 / 60.67 | element 7 |
| 14 | 18.893 | 0.8 | 1.84666 / 23.78 | element 8 |
| 15 | 4.313 | d15 | air |  |
| 16 | 19.027 | 2.2 | 1.84666 / 23.78 | element 9, asphere |
| 17 | -12117.666 | d17 | air |  |
| 18 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.6 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1.005 | 3.59202e-09 | 1.6964e-08 | -1.84829e-08 |
| 11 | -8.581 | -2.03082e-11 | 4.48326e-10 |  |
| 16 | 0.002 | -3.12266e-10 | 1.67936e-08 | 9.76314e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.823 | mm | 0.0313 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.672 | mm | 0.0627 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31.181 | mm | 0.125 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
