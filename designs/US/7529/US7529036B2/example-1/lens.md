# Zoom projection lens, 11 elements, 16.76 to 26.74 mm, f/2.08 to 2.69

- lens: US7529036B2/example-1
- source: US7529036B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.76 to 26.74
- f_number: 2.08 to 2.69
- half_field_deg: 33.7 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.76 to 26.74 mm at f/2.08 to 2.69,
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
| 1 | 16.76 | 2.08 | 33.7 | 19.57 | 0.5 | 33.5 | -0.4519846 |
| 2 | 21.18 | 2.31 | 27.7 | 9.83 | 1.76 | 38.89 | -0.5524745 |
| 3 | 26.74 | 2.69 | 22.4 | 2.21 | 3.9 | 44.87 | -0.688624 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.854 | 6.31 | 1.5168 / 64.2 | element 1 |
| 2 | 525.655 | 0.5 | air |  |
| 3 | 35.695 | 1.6 | 1.62041 / 60.3 | element 2 |
| 4 | 18.613 | 6.79 | air |  |
| 5 | -369.167 | 1.46 | 1.7495 / 35 | element 3 |
| 6 | 23.676 | 2.94 | air |  |
| 7 | 126.95 | 4.21 | 1.80518 / 25.4 | element 4 |
| 8 | -41.969 | 1.31 | 1.60311 / 60.7 | element 5 |
| 9 | 38.262 | d9 | air |  |
| 10 | 62.34 | 3.63 | 1.7725 / 49.6 | element 6 |
| 11 | -111.023 | 22.73 | air |  |
| 12 | 29.991 | 4.69 | 1.58913 / 61.3 | element 7 |
| 13 | -35.3 | d13 | air |  |
| 14 | -25.787 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -48.559 | 2.31 | air | asphere |
| 16 | -21.568 | 1.2 | 1.8061 / 33.3 | element 9 |
| 17 | 70.507 | 0.78 | air |  |
| 18 | -797.789 | 2.91 | 1.56883 / 56 | element 10 |
| 19 | -40.313 | 0.2 | air |  |
| 20 | 151.74 | 5.34 | 1.62299 / 58.2 | element 11 |
| 21 | -19.014 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -35.4308247 | 1.781597E-03 | -1.2370595E-03 | 4.0232455E-04 | -5.434721E-05 | 1.5845647E-06 | 3.3483656E-07 | -2.6066787E-08 | -5.8327006E-10 | 7.6380981E-11 |
| 15 | -462.9192592 | 1.6092469E-03 | -1.3607082E-03 | 4.4927065E-04 | -5.060132E-05 | 4.4295824E-08 | 2.9155911E-07 | 1.7407963E-08 | -5.0695225E-09 | 2.2420346E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.76 | mm | 0.067 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 21.18 | mm | 0.0847 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 26.74 | mm | 0.107 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
