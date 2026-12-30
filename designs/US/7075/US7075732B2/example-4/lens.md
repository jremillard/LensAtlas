# Zoom lens, 8 elements, 5.9 to 28.525 mm, f/2.8 to 4.9

- lens: US7075732B2/example-4
- source: US7075732B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 28.525
- f_number: 2.8 to 4.9
- half_field_deg: 38.55 to 8.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and imaging system
incorporating the same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.9 to
28.525 mm at f/2.8 to 4.9, with a half field of 38.55 to 8.9 degrees. The table gives 3 positions.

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
| 1 | 5.9 | 2.8 | 38.55 | 34.95 | 3.84 | 5.12 | 1.01762 |
| 2 | 12.897 | 3.6 | 19.7 | 9.91 | 11.2 | 6.76 | 1.022045 |
| 3 | 28.525 | 4.9 | 8.9 | 2.6 | 36.06 | 0.52 | 1.037161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.444 | 1.2 | 1.6393 / 44.87 | element 1 |
| 2 | 15.5 | 3.6 | air |  |
| 3 | 35.523 | 1.3 | 1.7432 / 49.34 | element 2 |
| 4 | 8.249 | 3.89 | air | asphere |
| 5 | 13.662 | 2.8 | 1.84666 / 23.78 | element 3 |
| 6 | 22.847 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 14.631 | 1.4 | 1.7725 / 49.6 | element 4, asphere |
| 9 | 34.012 | 0.1 | air |  |
| 10 | 10.239 | 3.19 | 1.7725 / 49.6 | element 5 |
| 11 | 26.955 | 1.83 | 1.84666 / 23.78 | element 6 |
| 12 | 7.358 | 1.71 | air |  |
| 13 | 36.6 | 3.14 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -21.35 | d14 | air |  |
| 15 | 16.805 | 2.7 | 1.497 / 81.54 | element 8 |
| 16 | -153.231 | d16 | air |  |
| 17 | infinity | 1.3 | 1.54771 / 62.84 | plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.595 | 8.57632E-06 | 2.89918E-08 | 1.2017E-09 | -2.23755E-11 |
| 8 | -2.293 | 5.18474E-05 | -3.33636E-07 | -1.97514E-09 | 0 |
| 13 | -0.059 | 9.11545E-08 | 8.13085E-07 | -1.6081E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.0236 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 12.897 | mm | 0.0516 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 28.525 | mm | 0.114 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
