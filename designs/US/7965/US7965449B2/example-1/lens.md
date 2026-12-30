# Projection lens, 14 elements, 9.7 mm, f/2.3

- lens: US7965449B2/example-1
- source: US7965449B2
- example: Table 1 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.7
- f_number: 2.3
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.7 mm at f/2.3, with a half field of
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
| 1 | 9.7 | infinity | 2.3 | 50.7 | 21.13 | 20.21 | 0.01301606 |
| 2 | 9.7 | 1200 | 2.3 | 50.7 | 19.44 | 21.9 | 0.007933049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.436 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -420.815 | 10 | air | asphere |
| 3 | 38.526 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 24.244 | 7.97 | air |  |
| 5 | 169.946 | 1.8 | 1.80518 / 25.5 | element 3 |
| 6 | 17.916 | d6 | air |  |
| 7 | -27.684 | 1.5 | 1.60311 / 60.7 | element 4 |
| 8 | 27.684 | 6 | 1.62004 / 36.3 | element 5 |
| 9 | -38.636 | d9 | air |  |
| 10 | 40.88 | 2.61 | 1.80518 / 25.5 | element 6 |
| 11 | infinity | -1 | air |  |
| 12 | infinity | 9.41 | air | stop |
| 13 | 27.41 | 1.2 | 1.7725 / 49.6 | element 7 |
| 14 | 17.241 | 8.95 | 1.48749 / 70.4 | element 8 |
| 15 | -22.62 | 0.1 | air |  |
| 16 | -21.854 | 1.5 | 1.7725 / 49.6 | element 9 |
| 17 | 21.854 | 9.33 | 1.48749 / 70.4 | element 10 |
| 18 | -21.854 | 1.79 | air |  |
| 19 | -919.526 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -208.534 | 1.99 | air | asphere |
| 21 | -73.905 | 1.5 | 1.80518 / 25.5 | element 12 |
| 22 | 31.974 | 6.92 | 1.497 / 81.6 | element 13 |
| 23 | -59.48 | 0.4 | air |  |
| 24 | 50.278 | 8.68 | 1.497 / 81.6 | element 14 |
| 25 | -33.637 | 13 | air |  |
| 26 | infinity | 26.3 | 1.5168 / 64.2 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.7756055E-04 | 1.7405304E-05 | -5.4892861E-07 | 3.114433E-09 | 9.8080681E-11 | -5.2542194E-13 | -1.6522972E-14 | -1.0328503E-17 | 1.4168236E-18 | 8.3890885E-21 |
| 2 | -4.7978309 | 2.1343861E-04 | 8.8824027E-06 | -1.0621232E-07 | -4.162025E-09 | -5.0516375E-11 | 4.1947132E-13 | 3.1957488E-14 | 4.216601E-16 | 6.2448618E-18 | -3.394075E-19 |
| 19 | -1 | 0 | -8.7553168E-06 | -4.4405706E-06 | 1.7949489E-07 | 3.3102559E-08 | -3.2230879E-09 | 7.2297331E-11 | 2.9107122E-12 | 0 | 0 |
| 20 | -1 | 0 | -1.5797861E-07 | -3.4704604E-06 | 1.6531191E-07 | 3.0864841E-09 | 1.3610341E-09 | -2.0563223E-10 | 8.375111E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.0388 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
