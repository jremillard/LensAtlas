# Projection lens, 6 elements, 6.4 mm, f/3

- lens: US7885009B2/example-13
- source: US7885009B2
- example: Table 13 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.4
- f_number: 3
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 6 elements and 2 aspheric surfaces. The focal length is 6.4 mm at f/3, with a half field of 36.6
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 720 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.558 | 0.8 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 4.023 | 2.041 | air | asphere |
| 3 | -186.258 | 5.306 | 1.8467 / 23.8 | element 2 |
| 4 | -13.106 | 1.388 | air |  |
| 5 | infinity | 2.15 | air |  |
| 6 | infinity | 1.149 | air | stop |
| 7 | -10.202 | 2.425 | 1.8052 / 25.4 | element 3 |
| 8 | -7.483 | 2.368 | air |  |
| 9 | -33.603 | 0.6 | 1.8467 / 23.8 | element 4 |
| 10 | 8.578 | 3.42 | 1.4875 / 70.2 | element 5 |
| 11 | -10.343 | 1.102 | air |  |
| 12 | 16.016 | 3.296 | 1.6516 / 58.5 | element 6 |
| 13 | -20.277 | 2.544 | air |  |
| 14 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 15 | infinity | 0.001902902 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.3296E-03 | -1.1367E-04 | 2.262E-06 | -3.1367E-08 |
| 2 | 0 | 2.6351E-03 | -9.7837E-05 | 1.6675E-06 | -9.1805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.0256 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 5 and 6, and does not say which one is the stop. Used is
  surface 6, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
