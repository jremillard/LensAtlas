# Zoom lens, 8 elements, 3.33 to 9.26 mm, f/2.8 to 4.9

- lens: US7042651B2/embodiment-6
- source: US7042651B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.26
- f_number: 2.8 to 4.9
- half_field_deg: 35.16 to 11.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 8 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.26 mm at f/2.8 to 4.9, with a half field of
35.16 to 11.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 35.16 | 5.38 | 0.5 | 1.65 | 0.4957928 |
| 2 | 5.57 | 3.71 | 19.87 | 2.68 | 1.3 | 3.55 | 0.4915848 |
| 3 | 9.26 | 4.9 | 11.72 | 0.5 | 3.35 | 3.67 | 0.4857138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.77 | 0.5 | 1.6204 / 60.3 | element 1, asphere |
| 2 | 3.36 | 0.7 | air |  |
| 3 | 7.9 | 0.5 | 1.4875 / 70.2 | element 2 |
| 4 | 5.03 | 0.9 | 1.7552 / 27.5 | element 3 |
| 5 | 15.26 | d5 | air | asphere |
| 6 | infinity | 0 | air | stop |
| 7 | 3.27 | 1.12 | 1.6204 / 60.3 | element 4, asphere |
| 8 | -10.87 | 0.1 | air |  |
| 9 | 4.96 | 0.96 | 1.6204 / 60.3 | element 5 |
| 10 | -5.3 | 0.5 | 1.74 / 28.3 | element 6 |
| 11 | 4.43 | d11 | air | asphere |
| 12 | -8.17 | 0.5 | 1.4875 / 70.2 | element 7 |
| 13 | 4.54 | d13 | air | asphere |
| 14 | 6.79 | 1.46 | 1.6204 / 60.3 | element 8 |
| 15 | -6.24 | 0.1 | air | asphere |
| 16 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.2294E-04 | -2.7934E-05 | 1.7803E-06 |
| 5 | 0 | -1.3734E-03 | -3.5501E-05 | -5.648E-06 |
| 7 | 0 | -8.1868E-04 | -1.5555E-04 | -1.9482E-05 |
| 11 | 0 | 1.2571E-02 | 1.4464E-03 | 6.7097E-04 |
| 13 | 0 | 1.3944E-03 | -1.1919E-03 | 1.1486E-04 |
| 15 | 0 | 2.563E-03 | -3.208E-05 | 6.5654E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 5.57 | mm | 0.006 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 9.26 | mm | 0.006 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
