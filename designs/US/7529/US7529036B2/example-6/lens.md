# Zoom projection lens, 11 elements, 16.76 to 26.73 mm, f/2.23 to 3.01

- lens: US7529036B2/example-6
- source: US7529036B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.76 to 26.73
- f_number: 2.23 to 3.01
- half_field_deg: 33.7 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.76 to 26.73 mm at f/2.23 to 3.01,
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
| 1 | 16.76 | 2.23 | 33.7 | 21.35 | 0.5 | 33.5 | -0.4606168 |
| 2 | 21.17 | 2.57 | 27.7 | 11.38 | 1.96 | 38.91 | -0.5617097 |
| 3 | 26.73 | 3.01 | 22.4 | 3.51 | 4.14 | 45.24 | -0.710524 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.372 | 5.25 | 1.51633 / 64.1 | element 1 |
| 2 | 873.148 | 0.5 | air |  |
| 3 | 43.676 | 1.7 | 1.6516 / 58.5 | element 2 |
| 4 | 19.977 | 5.51 | air |  |
| 5 | 109.312 | 1.4 | 1.744 / 44.8 | element 3 |
| 6 | 21.43 | 4.18 | air |  |
| 7 | 346.618 | 3.25 | 1.80518 / 25.4 | element 4 |
| 8 | -56.143 | 1.3 | 1.58913 / 61.2 | element 5 |
| 9 | 46.751 | d9 | air |  |
| 10 | 60.836 | 3.18 | 1.7725 / 49.6 | element 6 |
| 11 | -113.865 | 25.28 | air |  |
| 12 | 35.376 | 3.94 | 1.58913 / 61.2 | element 7 |
| 13 | -33.933 | d13 | air |  |
| 14 | -43.257 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -52.66 | 1.67 | air | asphere |
| 16 | -22.77 | 1.2 | 1.78472 / 25.7 | element 9 |
| 17 | 89.207 | 1.62 | air |  |
| 18 | 703.257 | 2.72 | 1.51633 / 64.1 | element 10 |
| 19 | -48.434 | 0.2 | air |  |
| 20 | -114.971 | 4.41 | 1.58144 / 40.7 | element 11 |
| 21 | -18.785 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -279.7129675 | 1.2317539E-03 | -1.345243E-03 | 4.3164533E-04 | -5.7319367E-05 | 1.5078908E-06 | 3.7941071E-07 | -2.4323454E-08 | -1.4471165E-09 | 1.2155892E-10 |
| 15 | -646.2737754 | 1.190418E-03 | -1.4018855E-03 | 4.650623E-04 | -5.6097833E-05 | 1.4859077E-07 | 3.9858107E-07 | 1.6914337E-08 | -6.8339868E-09 | 3.3050449E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.76 | mm | 0.067 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 21.17 | mm | 0.0847 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 26.73 | mm | 0.107 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
