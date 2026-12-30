# Zoom lens, 8 elements, 3.33 to 9.37 mm, f/2.8 to 4.93

- lens: US7042651B2/embodiment-9
- source: US7042651B2
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.37
- f_number: 2.8 to 4.93
- half_field_deg: 34.295 to 11.43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 8 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.37 mm at f/2.8 to 4.93, with a half field of
34.295 to 11.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 34.295 | 6.09 | 0.5 | 1.46 | 0.5154427 |
| 2 | 5.59 | 3.73 | 19.75 | 3.13 | 1.42 | 3.5 | 0.5224096 |
| 3 | 9.37 | 4.93 | 11.43 | 0.69 | 4.4 | 2.97 | 0.5339462 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.75 | 0.5 | 1.5891 / 61.1 | element 1, asphere |
| 2 | 3.47 | 0.59 | air |  |
| 3 | 5.82 | 0.94 | 1.7552 / 27.5 | element 2 |
| 4 | 31.33 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.95 | 0.91 | 1.6204 / 60.3 | element 3, asphere |
| 7 | -11.2 | 0.23 | air |  |
| 8 | 4.74 | 0.93 | 1.6204 / 60.3 | element 4 |
| 9 | -6.12 | 0.5 | 1.7215 / 29.2 | element 5 |
| 10 | 4.17 | d10 | air | asphere |
| 11 | -3.02 | 0.5 | 1.4875 / 70.2 | element 6 |
| 12 | -3.58 | 0.1 | air |  |
| 13 | 5.39 | 0.5 | 1.4875 / 70.2 | element 7 |
| 14 | 2.61 | d14 | air | asphere |
| 15 | 6.96 | 1.5 | 1.5891 / 61.1 | element 8 |
| 16 | -6.11 | 0.1 | air | asphere |
| 17 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.8626E-03 | -2.5107E-04 | 9.2245E-06 |
| 4 | 0 | 3.5638E-04 | -8.5272E-05 | -1.1454E-06 |
| 6 | 0 | -2.1138E-04 | -7.4751E-05 | -6.3469E-06 |
| 10 | 0 | 7.7897E-03 | 7.6306E-04 | 1.8375E-04 |
| 14 | 0 | -3.2368E-03 | -9.036E-04 | -3.8692E-05 |
| 16 | 0 | 2.1287E-03 | -4.2152E-05 | 8.9406E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 5.59 | mm | 0.006 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 9.37 | mm | 0.006 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
