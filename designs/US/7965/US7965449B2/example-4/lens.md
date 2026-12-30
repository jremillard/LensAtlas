# Projection lens, 14 elements, 9.69 mm, f/2

- lens: US7965449B2/example-4
- source: US7965449B2
- example: Table 4 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.69
- f_number: 2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.69 mm at f/2, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.69 | infinity | 2 | 50.7 | 18.59 | 19.97 | 0.006729636 |
| 2 | 9.69 | 1200 | 2 | 50.7 | 17.23 | 21.33 | 0.002779175 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.429 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -360.503 | 10 | air | asphere |
| 3 | 37.267 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 23.378 | 7.4 | air |  |
| 5 | 127.155 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 17.129 | d6 | air |  |
| 7 | -24.879 | 1.5 | 1.60311 / 60.7 | element 4 |
| 8 | 31.392 | 6 | 1.62004 / 36.3 | element 5 |
| 9 | -35.434 | d9 | air |  |
| 10 | 41.63 | 3.22 | 1.84666 / 23.8 | element 6 |
| 11 | -372.15 | -1 | air |  |
| 12 | infinity | 8.33 | air | stop |
| 13 | 27.513 | 1.2 | 1.804 / 46.6 | element 7 |
| 14 | 17.241 | 0.1 | air |  |
| 15 | 17.374 | 8.67 | 1.48749 / 70.4 | element 8 |
| 16 | -24.133 | 1.5 | 1.83481 / 42.7 | element 9 |
| 17 | 23.963 | 7.85 | 1.5168 / 64.2 | element 10 |
| 18 | -28.409 | 2.01 | air |  |
| 19 | 2343.358 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -199.988 | 2.41 | air | asphere |
| 21 | -136.812 | 1.5 | 1.84666 / 23.8 | element 12 |
| 22 | 30.517 | 7.61 | 1.497 / 81.6 | element 13 |
| 23 | -51.258 | 0.4 | air |  |
| 24 | 52.034 | 8.62 | 1.497 / 81.6 | element 14 |
| 25 | -33.557 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.6977803E-04 | 1.9277078E-05 | -6.1173583E-07 | 3.2991797E-09 | 1.1475018E-10 | -3.5565871E-13 | -1.9472121E-14 | -1.6429126E-16 | -3.9490861E-19 | 7.9986501E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 2.1189376E-04 | 9.7683723E-06 | -1.1016386E-07 | -4.8014509E-09 | -6.1139883E-11 | 4.4887829E-13 | 3.8840552E-14 | 6.193828E-16 | 8.2256912E-18 | -4.7141376E-19 | 0 | 0 | 0 | 0 |
| 19 | -1 | 0 | 2.3964874E-05 | -4.5560093E-06 | 1.2642946E-07 | 4.2275418E-08 | -3.0488724E-09 | -2.9056328E-11 | 6.1411881E-12 | 1.0175896E-14 | 1.6602866E-15 | 1.6333718E-16 | 1.0738784E-17 | -1.1681298E-18 | -1.0724859E-19 |
| 20 | -1 | 0 | 3.2906105E-05 | -4.6542662E-06 | 2.8824687E-07 | 4.1290186E-09 | 7.4391795E-10 | -2.2621346E-10 | 1.0319876E-11 | 2.004638E-14 | 1.9147093E-15 | 1.0416743E-16 | 1.4106586E-18 | -6.5604184E-19 | -9.4855253E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.69 | mm | 0.0388 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
