# Zoom lens, 5 elements, 3.35 to 6.43 mm, f/2.89 to 4.39

- lens: US6898023B2/table-2
- source: US6898023B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 6.43
- f_number: 2.89 to 4.39
- half_field_deg: 30.65 to 15.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 3.35 to 6.43 mm at f/2.89 to 4.39, with a half field of 30.65 to 15.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 2.89 | 30.65 | 1 | 5.7 | 4.655 | 0.99989 |
| 2 | 4.75 | 3.6 | 21.55 | 2.982 | 1.413 | 6.96 | 0.999771 |
| 3 | 6.43 | 4.39 | 15.95 | 1.318 | 0.8 | 9.237 | 0.999904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.751 | 1.25 | 1.50914 / 56.4 | element 1 |
| 2 | 3.427 | 1.7 | air | asphere |
| 3 | infinity | 4.7 | 1.58385 / 30.3 |  |
| 4 | infinity | d4 | air |  |
| 5 | -45 | 1.25 | 1.50914 / 56.4 | element 2 |
| 6 | 45 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.8 | 3 | 1.50914 / 56.4 | element 3, asphere |
| 9 | -8.084 | 0.8 | air |  |
| 10 | -39.076 | 1.5 | 1.58385 / 30.3 | element 4 |
| 11 | 20.91 | 0.9 | air | asphere |
| 12 | 18.039 | 2 | 1.50914 / 56.4 | element 5, asphere |
| 13 | -73.116 | d13 | air |  |
| 14 | infinity | 1.2 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.487 | -6.882592E-04 | 6.217665E-06 | 1.615279E-06 | -3.138584E-07 |
| 8 | -2 | 5.790936E-04 | 5.066817E-05 | -8.724338E-06 | -1.568151E-06 |
| 11 | -16.6 | 1.230093E-04 | -1.160219E-04 | -1.716015E-05 | -9.113209E-07 |
| 12 | -28 | -0.00145077 | -2.387584E-04 | -1.219637E-05 | -4.467548E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 4.75 | mm | 0.019 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 6.43 | mm | 0.0257 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
