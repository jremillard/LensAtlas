# Zoom lens, 8 elements, 10.67 to 30.73 mm, f/2.88 to 5.55

- lens: US7830615B2/embodiment-3
- source: US7830615B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.67 to 30.73
- f_number: 2.88 to 5.55
- half_field_deg: 38.26 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 5 aspheric surfaces. The focal length is 10.67 to 30.73 mm at f/2.88 to 5.55, with a
half field of 38.26 to 14.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 10.67 | 2.88 | 38.26 | 20.035 | 7.244 | 5.2 | 1.341837 |
| 2 | 18.17 | 3.88 | 23.71 | 8.568 | 15.961 | 4.571 | 1.280749 |
| 3 | 30.73 | 5.55 | 14.45 | 2 | 29.162 | 3.192 | 1.339597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.177 | 0.95 | 1.883 / 40.8 | element 1 |
| 2 | 12.18 | 0.1 | 1.5342 / 41.7 | element 2 |
| 3 | 10.537 | 3.63 | air | asphere |
| 4 | 18.609 | 3 | 1.84666 / 23.8 | element 3 |
| 5 | 53.037 | d5 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 9.385 | 3.617 | 1.85135 / 40.1 | element 4, asphere |
| 8 | -12.166 | 0.636 | 1.6398 / 34.6 | element 5 |
| 9 | 11.213 | 0.474 | air |  |
| 10 | 9.78 | 1.238 | 2.00069 / 25.5 | element 6 |
| 11 | 4.83 | 2.135 | 1.6935 / 53.2 | element 7 |
| 12 | 9.439 | d12 | air | asphere |
| 13 | 39.886 | 3.36 | 1.6935 / 53.2 | element 8, asphere |
| 14 | -30.752 | d14 | air | asphere |
| 15 | infinity | 1.8 | 1.51872 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.20163E-04 | -2.6847E-07 | -2.92205E-09 | -5.80228E-11 |
| 7 | 0 | -1.03215E-04 | -4.05742E-07 | -8.95031E-08 | 1.77523E-09 |
| 12 | 0 | 2.76128E-04 | 1.26262E-05 | -1.12894E-06 | 3.27515E-08 |
| 13 | 0 | 7.91571E-05 | -1.51823E-07 | -3.56747E-09 | -1.73138E-11 |
| 14 | 0 | 1.60709E-04 | -9.84738E-07 | -3.08422E-09 | 1.65006E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.67 | mm | 0.0427 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 18.17 | mm | 0.0727 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 30.73 | mm | 0.123 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Misprint corrected:** the index of element 1 is printed 1.88830 with the Abbe number 40.8.
  Embodiments 1 and 2 have 1.88300 / 40.8, a glass that exists. With 1.88300 all three focal lengths
  agree with the printed ones to 0.1 % and the image stays in place to 0.06 mm. With 1.88830 it
  moves by 0.34 mm.
