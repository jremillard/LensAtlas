# Projection lens, 6 elements, 8 mm, f/3.01

- lens: US7885009B2/example-15
- source: US7885009B2
- example: Table 15 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8
- f_number: 3.01
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 2 aspheric surfaces. The focal length is 8 mm at f/3.01, with a half field of
30.8 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 200 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.269 | 0.892 | 1.8035 / 40.4 | element 1, asphere |
| 2 | 4.239 | 2.599 | air | asphere |
| 3 | -162.787 | 2.473 | 1.8467 / 23.8 | element 2 |
| 4 | -12.513 | 2.233 | air |  |
| 5 | infinity | 2.469 | air | stop |
| 6 | -10.863 | 2.293 | 1.8 / 29.8 | element 3 |
| 7 | -7.392 | 0 | air |  |
| 8 | infinity | 3.927 | air |  |
| 9 | -112.978 | 0.761 | 1.8467 / 23.8 | element 4 |
| 10 | 9.47 | 3.187 | 1.497 / 81.5 | element 5 |
| 11 | -11.383 | 5.609 | air |  |
| 12 | 18.755 | 3.726 | 1.713 / 53.9 | element 6 |
| 13 | -37.347 | 1.293 | air |  |
| 14 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 15 | infinity | 0.01419345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.2297 | -1.5722E-03 | 2.9996E-03 | -4.5749E-04 | -8.6309E-05 | 2.0006E-06 | 2.7884E-06 | 3.563E-07 | 3.812E-09 | -4.8195E-08 | 4.9639E-09 | 9.0705E-10 | -1.8973E-10 | 0 | 4.4873E-27 | 4.4616E-29 | 1.6121E-29 | 1.6121E-31 |
| 2 | -0.5965 | -5.827E-05 | 1.7781E-03 | 1.5505E-03 | -6.3307E-04 | -1.2882E-06 | 2.1714E-05 | -2.2774E-06 | 1.1914E-06 | -7.8052E-07 | 2.7517E-07 | -3.9745E-08 | 0 | 4.4873E-25 | 1.6474E-25 | 1.6121E-27 | 1.6121E-29 | 1.6121E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.032 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 5 and 8, and does not say which one is the stop. Used is
  surface 5, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
