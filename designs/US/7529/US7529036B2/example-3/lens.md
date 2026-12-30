# Zoom projection lens, 11 elements, 16.74 to 26.7 mm, f/2.25 to 2.96

- lens: US7529036B2/example-3
- source: US7529036B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.74 to 26.7
- f_number: 2.25 to 2.96
- half_field_deg: 33.7 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.74 to 26.7 mm at f/2.25 to 2.96,
with a half field of 33.7 degrees at the wide end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2.25 | 33.7 | 22.7 | 1.03 | 33.5 | -0.4664772 |
| 2 | 21.15 | 2.55 | 27.7 | 12.37 | 2.22 | 38.51 | -0.5628549 |
| 3 | 26.7 | 2.96 | 22.4 | 4.2 | 3.95 | 44.48 | -0.7046033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.752 | 5.38 | 1.51633 / 64.1 | element 1 |
| 2 | 1270.6 | 0.5 | air |  |
| 3 | 44.433 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 20.085 | 5.74 | air |  |
| 5 | 235.594 | 1.4 | 1.79952 / 42.2 | element 3 |
| 6 | 24.412 | 3.12 | air |  |
| 7 | 131.127 | 3.58 | 1.80518 / 25.4 | element 4 |
| 8 | -61.913 | 1.3 | 1.56384 / 60.7 | element 5 |
| 9 | 45.028 | d9 | air |  |
| 10 | 68.033 | 2.7 | 1.83481 / 42.7 | element 6 |
| 11 | -157.886 | 25.2 | air |  |
| 12 | 29.651 | 4.25 | 1.56384 / 60.7 | element 7 |
| 13 | -35.417 | d13 | air |  |
| 14 | -38.438 | 1 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -30.502 | 0.2 | air | asphere |
| 16 | -30.49 | 1.3 | 1.84666 / 23.8 | element 9 |
| 17 | 47.855 | 0.67 | air |  |
| 18 | 153.294 | 3.49 | 1.60311 / 60.7 | element 10 |
| 19 | -32.41 | 0.75 | air |  |
| 20 | -22.322 | 3.63 | 1.80518 / 25.4 | element 11 |
| 21 | -17.714 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 0.2026293 | 2.1622432E-03 | -1.3714589E-03 | 4.3902157E-04 | -6.5281237E-05 | 2.0206089E-06 | 4.8411472E-07 | -3.2480334E-08 | -2.1514392E-09 | 1.8075914E-10 |
| 15 | -114.9230008 | 2.2533338E-03 | -1.9898425E-03 | 5.5498001E-04 | -7.1599954E-05 | 2.6290302E-06 | 1.2997889E-07 | 3.344287E-08 | -7.2612794E-09 | 3.2828538E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 21.15 | mm | 0.0846 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
