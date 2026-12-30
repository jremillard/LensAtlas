# Zoom lens, 6 elements, 4.98 to 13.45 mm, f/3.24 to 5.43

- lens: US7362509B2/table-2
- source: US7362509B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 13.45
- f_number: 3.24 to 5.43
- half_field_deg: 30.45 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 4.98 to 13.45 mm at f/3.24 to 5.43, with a half field of 30.45 to
11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.98 | 3.24 | 30.45 | 9.95 | 5.862 | 0.500404 |
| 2 | 9.21 | 4.33 | 17 | 3.435 | 9.368 | 0.500299 |
| 3 | 13.45 | 5.43 | 11.75 | 1.022 | 12.874 | 0.500203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.782 | 1.3 | 1.8047 / 40.9 | element 1 |
| 2 | 3.542 | 1.6 | air | asphere |
| 3 | 5.939 | 1.4 | 1.84666 / 23.8 | element 2 |
| 4 | 10.737 | d4 | air |  |
| 5 | 6.027 | 1.3 | 1.48419 / 70 | element 3, asphere |
| 6 | -22.61 | 0.15 | air |  |
| 7 | 3.524 | 1.2 | 1.60342 / 38 | element 4 |
| 8 | 10.1 | 0.55 | 1.84666 / 23.8 | element 5 |
| 9 | 2.889 | 0.9 | air |  |
| 10 | 13.393 | 1.3 | 1.5145 / 63.1 | element 6 |
| 11 | -10.678 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.607 | 4.06161E-04 | 9.79381E-06 | -4.80235E-08 | 1.09813E-09 | -4.24872E-09 |
| 5 | 0.1 | -8.10788E-04 | -2.86943E-05 | -1.58529E-06 | -7.43342E-08 | 0 |
| 11 | 0 | 1.98062E-04 | 5.20873E-06 | 2.156492E-07 | 5.21528E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.006 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 9.21 | mm | 0.0368 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.006 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 13.45 | mm | 0.0538 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.006 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
