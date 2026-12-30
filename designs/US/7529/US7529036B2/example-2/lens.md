# Zoom projection lens, 11 elements, 16.75 to 26.71 mm, f/2.21 to 2.93

- lens: US7529036B2/example-2
- source: US7529036B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.75 to 26.71
- f_number: 2.21 to 2.93
- half_field_deg: 33.7 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.75 to 26.71 mm at f/2.21 to 2.93,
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
| 1 | 16.75 | 2.21 | 33.7 | 23.94 | 0.5 | 33.5 | -0.4596534 |
| 2 | 21.15 | 2.52 | 27.7 | 13.51 | 1.9 | 38.18 | -0.5535288 |
| 3 | 26.71 | 2.93 | 22.4 | 5.28 | 3.83 | 43.83 | -0.6896958 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.725 | 5.26 | 1.51633 / 64.1 | element 1 |
| 2 | 1007.188 | 0.5 | air |  |
| 3 | 43.572 | 0.9 | 1.6516 / 58.5 | element 2 |
| 4 | 20.715 | 5.56 | air |  |
| 5 | 114.142 | 0.9 | 1.79952 / 42.2 | element 3 |
| 6 | 23.479 | 3.65 | air |  |
| 7 | 129.456 | 4.63 | 1.80518 / 25.4 | element 4 |
| 8 | -68.141 | 1.5 | 1.56384 / 60.7 | element 5 |
| 9 | 38.158 | d9 | air |  |
| 10 | 61.988 | 2.9 | 1.83481 / 42.7 | element 6 |
| 11 | -122.337 | 22.55 | air |  |
| 12 | 30.027 | 4.24 | 1.56384 / 60.7 | element 7 |
| 13 | -34.762 | d13 | air |  |
| 14 | -37.368 | 1 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -107.085 | 2.51 | air | asphere |
| 16 | -17.164 | 0.9 | 1.84666 / 23.8 | element 9 |
| 17 | 43.946 | 0.2 | air |  |
| 18 | 52.098 | 4.14 | 1.60311 / 60.7 | element 10 |
| 19 | -27.831 | 0.2 | air |  |
| 20 | -147.678 | 4 | 1.80518 / 25.4 | element 11 |
| 21 | -21.436 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -102.9216983 | 1.5163079E-03 | -1.1456092E-03 | 4.0857646E-04 | -5.6920813E-05 | 9.7678014E-07 | 4.5800943E-07 | -1.5635108E-08 | -3.68217E-09 | 2.339946E-10 |
| 15 | -2416.728325 | 1.4028474E-03 | -1.0306284E-03 | 4.0780492E-04 | -5.5341152E-05 | 5.0725079E-07 | 4.1678188E-07 | 7.126393E-09 | -6.1489396E-09 | 3.2173875E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.75 | mm | 0.067 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 21.15 | mm | 0.0846 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 26.71 | mm | 0.107 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
