# Zoom lens, 12 elements, 6.18 to 84.99 mm, f/2.89 to 3.83

- lens: US7088522B2/example-3
- source: US7088522B2
- example: Numerical example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 84.99
- f_number: 2.89 to 3.83
- half_field_deg: 29.9 to 2.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 6.18 to 84.99 mm at f/2.89 to 3.83, with a half field of 29.9
to 2.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.89 | 29.9 | 0.8 | 28.69 | 9.6 | 6.36 | 2.3 | 8.777891 |
| 2 | 35.11 | not given | not given | 26.81 | 8.24 | 1.93 | 6.1 | 7.11 | 8.77944 |
| 3 | 84.99 | 3.83 | 2.4 | 35.03 | 2.47 | 1.419 | 13.85 | -0.99 | 8.769135 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.442 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 38.194 | 4.8 | 1.43875 / 95 | element 2 |
| 3 | -293.365 | 0.2 | air |  |
| 4 | 34.133 | 2.96 | 1.772499 / 49.6 | element 3 |
| 5 | 89.625 | d5 | air |  |
| 6 | 36.111 | 0.9 | 1.8061 / 33.3 | element 4 |
| 7 | 8.347 | 5.3 | air |  |
| 8 | -22.065 | 0.75 | 1.518229 / 58.9 | element 5 |
| 9 | 29.872 | 0.5 | air |  |
| 10 | 16.281 | 2.5 | 1.92286 / 18.9 | element 6 |
| 11 | 117.153 | 0.7 | 1.698947 / 30.1 | element 7 |
| 12 | 26.862 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 10.957 | 2.7 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -147.576 | 2.3 | air |  |
| 16 | 15.075 | 0.7 | 1.84666 / 23.9 | element 9 |
| 17 | 8.975 | 0.8 | air |  |
| 18 | 30.045 | 1.6 | 1.48749 / 70.2 | element 10 |
| 19 | 93.659 | 1.16 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 20.797 | 2.4 | 1.696797 / 55.5 | element 11 |
| 22 | -18.374 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -56.85 | d23 | air |  |
| 24 | infinity | 2.2 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | -0.884565 | -7.69796E-05 | 1.02238E-04 | -5.8223E-05 | 1.98882E-05 | -3.81536E-06 | 3.57873E-07 | -2.41046E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Numerical example 3 in text.md |
| f_2 | focal length | position 2 | 35.11 | mm | 0.14 | printed | Numerical example 3 in text.md |
| f_3 | focal length | position 3 | 84.99 | mm | 0.34 | printed | Numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of coefficients calls the aspheric surface R13; in this example R13 is the stop and the
  table marks R14 as aspheric.
- The table prints the space D13 behind the stop only once, 9.6. It fits the shortest focal length
  only. The text says that the stop moves by itself during zooming, so this space varies; its values
  for the other two positions, 1.93 and 1.419, are calculated here from the printed focal lengths.
  With them the image stays in place within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
