# Projection lens, 8 elements, 7.6 mm, f/2.8

- lens: US7885009B2/example-26
- source: US7885009B2
- example: Table 26 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.6
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 7.6 mm at f/2.8, with a half field of
31.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 180 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.229 | 0.8 | 1.74 / 28.3 | element 1 |
| 2 | 4.45 | 1.46 | air |  |
| 3 | 7.8 | 2 | 1.491 / 57.6 | element 2, asphere |
| 4 | 6.619 | 1.57 | air | asphere |
| 5 | 14.081 | 5.5 | 1.7847 / 25.7 | element 3 |
| 6 | -12.532 | 2.15 | air |  |
| 7 | infinity | 2.67 | air | stop |
| 8 | -17.214 | 0.8 | 1.8061 / 33.3 | element 4 |
| 9 | 13.525 | 2 | air |  |
| 10 | 40.568 | 3 | 1.7292 / 54.7 | element 5 |
| 11 | -9.52 | 1.35 | air |  |
| 12 | 27.766 | 0.8 | 1.8467 / 23.8 | element 6 |
| 13 | 9.839 | 3 | 1.497 / 81.5 | element 7 |
| 14 | -25.445 | 0.1 | air |  |
| 15 | 14.426 | 2 | 1.4875 / 70.2 | element 8 |
| 16 | 301.906 | 3.4 | air |  |
| 17 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 18 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 19 | infinity | 0.00373601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 7.2078E-05 | 2.3139E-03 | -1.0333E-03 | 1.6107E-04 | 5.5693E-06 | -1.1862E-06 | 1.5435E-06 | 2.6429E-07 | -1.878E-07 | -9.9748E-08 | 2.7997E-09 | 1.4969E-08 | -2.2535E-09 |
| 4 | -1 | -1.3696E-03 | 3.9854E-03 | -1.7348E-03 | -2.676E-04 | 2.7567E-04 | 4.4089E-05 | -2.2054E-05 | -9.7358E-06 | 6.5086E-07 | 1.0996E-06 | 6.8375E-08 | -9.6556E-08 | 1.0113E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6 | mm | 0.0304 | printed | Table 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 7 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
