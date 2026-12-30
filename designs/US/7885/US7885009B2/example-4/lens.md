# Projection lens, 4 elements, 9.9 mm, f/2.51

- lens: US7885009B2/example-4
- source: US7885009B2
- example: Table 4 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.9
- f_number: 2.51
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 4 elements and 2 aspheric surfaces. The focal length is 9.9 mm at f/2.51, with a half field of
22.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.822 | 1.46 | 1.8467 / 23.8 | element 1 |
| 2 | -34.545 | 1.2 | air |  |
| 3 | infinity | 2.73 | air | stop |
| 4 | infinity | 1.91 | air |  |
| 5 | -4.496 | 0.6 | 1.8467 / 23.8 | element 2 |
| 6 | 25.212 | 0.14 | air |  |
| 7 | 200.003 | 3.9 | 1.7725 / 49.6 | element 3 |
| 8 | -5.723 | 0.1 | air |  |
| 9 | 16.985 | 2.56 | 1.768 / 49.2 | element 4, asphere |
| 10 | -24.797 | 2.16 | air | asphere |
| 11 | infinity | 12 | 1.7725 / 49.6 | glass block or cover glass |
| 12 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 13 | infinity | 0.007368809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.1144E-04 | -2.2527E-05 | 5.1184E-07 | 1.1023E-09 |
| 10 | 0 | -6.3742E-05 | -2.3335E-05 | 4.9603E-07 | -9.3911E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.9 | mm | 0.0396 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 3 and 4, and does not say which one is the stop. Used is
  surface 3, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
