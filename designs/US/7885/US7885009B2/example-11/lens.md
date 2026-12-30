# Projection lens, 5 elements, 10.6 mm, f/3

- lens: US7885009B2/example-11
- source: US7885009B2
- example: Table 11 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.6
- f_number: 3
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 5 elements and 2 aspheric surfaces. The focal length is 10.6 mm at f/3, with a half field of
24.1 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.812 | 0.8 | 1.8467 / 23.8 | element 1 |
| 2 | 3.592 | 3.213 | air |  |
| 3 | infinity | 0.5 | air | stop |
| 4 | 10.563 | 1.412 | 1.8467 / 23.8 | element 2 |
| 5 | 18.558 | 2.056 | air |  |
| 6 | -3.774 | 0.6 | 1.8467 / 23.8 | element 3 |
| 7 | 16.949 | 3.274 | 1.8348 / 42.7 | element 4 |
| 8 | -8.256 | 1.033 | air |  |
| 9 | 27.132 | 4.32 | 1.755 / 52.3 | element 5, asphere |
| 10 | -8.454 | 1.097 | air | asphere |
| 11 | infinity | 11.5 | 1.713 / 53.9 | glass block or cover glass |
| 12 | infinity | 1.5 | air |  |
| 13 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 14 | infinity | -0.003929847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.5954E-04 | 8.7617E-07 | 9.2452E-09 | -1.6296E-10 |
| 10 | 0 | 2.6779E-04 | 6.7616E-07 | 9.1987E-09 | 4.5472E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6 | mm | 0.046 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 3 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
