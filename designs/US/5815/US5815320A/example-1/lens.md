# Zoom lens, 10 elements, 38.12 to 107.19 mm, f/3.73 to 8.28

- lens: US5815320A/example-1
- source: US5815320A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.12 to 107.19
- f_number: 3.73 to 8.28
- half_field_deg: 29.6 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 38.12 to 107.19 mm at f/3.73 to 8.28, with a half field of 29.6 to 11.4
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 38.12 | 3.73 | 29.6 | 1.24 | 3.5 | 13.81 | 6.779577 |
| 2 | 80 | not given | not given | 9.49 | 6.22 | 3.86 | 35.52505 |
| 3 | 107.19 | 8.28 | 11.4 | 13.06 | 6.01 | 1.06 | 53.31812 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.798 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -84.318 | 0.15 | air |  |
| 3 | 35.591 | 1.9 | 1.713 / 53.8 | element 2 |
| 4 | -86.953 | d4 | air |  |
| 5 | -37.32 | 1.2 | 1.60311 / 60.7 | element 3 |
| 6 | -32.03 | 0.7 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -16.527 | 0.8 | 1.60311 / 60.7 | element 4 |
| 9 | 26.302 | 0.95 | air |  |
| 10 | 19.051 | 2.5 | 1.80518 / 25.4 | element 5 |
| 11 | 512.458 | 1.48 | air |  |
| 12 | 25.542 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 10.34 | 5.2 | 1.58313 / 59.4 | element 7 |
| 14 | -19.055 | d14 | air | asphere |
| 15 | -23.107 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -17.072 | 0.2 | air |  |
| 17 | -22.179 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | -175.187 | 3.69 | air |  |
| 19 | -20.279 | 1.5 | 1.6968 / 55.5 | element 10 |
| 20 | -76.626 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 14 | 0 | -3.20745E-05 | 4.45969E-05 | 2.48125E-07 | -2.33496E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.12 | mm | 0.152 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 107.19 | mm | 0.429 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 18 is printed 175.187. Example 14, the same lens with another middle
  position, prints -175.187; with it the three focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
