# Zoom lens, 7 elements, 3.33 to 9.19 mm, f/2.8 to 4.9

- lens: US7042651B2/embodiment-2
- source: US7042651B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.19
- f_number: 2.8 to 4.9
- half_field_deg: 36.31 to 12.105
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.19 mm at f/2.8 to 4.9, with a half field of
36.31 to 12.105 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 36.31 | 6.1 | 0.8 | 1.76 | 0.4923586 |
| 2 | 5.54 | 3.74 | 20.54 | 3.26 | 1.79 | 3.61 | 0.4691233 |
| 3 | 9.19 | 4.9 | 12.105 | 0.8 | 6.1 | 1.76 | 0.4514259 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.21 | 0.5 | 1.5891 / 61.1 | element 1, asphere |
| 2 | 3.51 | 0.74 | air |  |
| 3 | 6.94 | 0.92 | 1.7552 / 27.5 | element 2 |
| 4 | 101.6 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.21 | 1.17 | 1.6204 / 60.3 | element 3, asphere |
| 7 | -11.33 | 0.1 | air |  |
| 8 | 6.85 | 0.93 | 1.6204 / 60.3 | element 4 |
| 9 | -6.16 | 0.5 | 1.7215 / 29.2 | element 5 |
| 10 | 3.88 | d10 | air | asphere |
| 11 | -19.73 | 0.5 | 1.4875 / 70.2 | element 6 |
| 12 | 8.04 | d12 | air | asphere |
| 13 | 8.57 | 1.24 | 1.6385 / 55.4 | element 7 |
| 14 | -7.6 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.7602E-03 | -2.3258E-04 | 1.1012E-05 |
| 4 | 0 | -9.8689E-05 | -1.0096E-04 | -3.0657E-06 |
| 6 | 0 | -1.6343E-03 | -1.8322E-04 | -2.1419E-05 |
| 10 | 0 | 1.0861E-02 | 1.2415E-03 | 4.0454E-04 |
| 12 | 0 | 1.8531E-03 | -5.2742E-04 | 5.4633E-05 |
| 14 | 0 | 9.5703E-04 | 1.8578E-05 | -2.2208E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 5.54 | mm | 0.006 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 9.19 | mm | 0.006 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
