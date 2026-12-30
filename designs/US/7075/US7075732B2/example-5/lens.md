# Zoom lens, 8 elements, 5.845 to 28.549 mm, f/2.8 to 4.9

- lens: US7075732B2/example-5
- source: US7075732B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.845 to 28.549
- f_number: 2.8 to 4.9
- half_field_deg: 38.9 to 8.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 8 elements and 4 aspheric surfaces. The focal length is 5.845 to
28.549 mm at f/2.8 to 4.9, with a half field of 38.9 to 8.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.845 | 2.8 | 38.9 | 33.92 | 3.21 | 5.73 | 1.021519 |
| 2 | 12.902 | 3.5 | 19.55 | 10.03 | 12 | 6.16 | 1.033878 |
| 3 | 28.549 | 4.9 | 8.95 | 0.76 | 34.73 | 2.6 | 1.072728 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.139 | 1.2 | 1.7432 / 49.34 | element 1 |
| 2 | 14.2 | 3.3 | air |  |
| 3 | 26.285 | 1.3 | 1.7432 / 49.34 | element 2 |
| 4 | 8.448 | 3.66 | air | asphere |
| 5 | 13.75 | 3.39 | 1.84666 / 23.78 | element 3 |
| 6 | 23.17 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 15.165 | 1.72 | 1.788 / 47.37 | element 4, asphere |
| 9 | 33.388 | 0.1 | air |  |
| 10 | 9.515 | 2.96 | 1.7432 / 49.34 | element 5 |
| 11 | 26.822 | 1.58 | 1.84666 / 23.78 | element 6 |
| 12 | 7.283 | 1.63 | air |  |
| 13 | 35.704 | 3.1 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -19.396 | d14 | air |  |
| 15 | 18.643 | 2.7 | 1.497 / 81.54 | element 8 |
| 16 | -371.719 | d16 | air | asphere |
| 17 | infinity | 1.3 | 1.54771 / 62.84 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.606 | 5.96675E-06 | -5.12154E-10 | 1.15133E-09 | -2.2129E-11 |
| 8 | -2.476 | 4.45482E-05 | -4.22739E-07 | -1.96055E-09 | 0 |
| 13 | -0.199 | 8.9536E-06 | 7.49249E-07 | 3.59024E-10 | 0 |
| 16 | 0 | 1.54951E-05 | -4.9131E-07 | 1.39082E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.845 | mm | 0.0234 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 12.902 | mm | 0.0516 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 28.549 | mm | 0.114 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
