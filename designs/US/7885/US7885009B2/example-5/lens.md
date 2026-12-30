# Projection lens, 4 elements, 7.8 mm, f/2.4

- lens: US7885009B2/example-5
- source: US7885009B2
- example: Table 5 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.8
- f_number: 2.4
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 4 elements and 2 aspheric surfaces. The focal length is 7.8 mm at f/2.4, with a half field of
22.9 degrees. The last block of glass stands for the prism and the cover glass of the display.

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
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.562 | 1.37 | 1.8467 / 23.8 | element 1 |
| 2 | -15.813 | 1.34 | air |  |
| 3 | infinity | 2.01 | air | stop |
| 4 | -3.239 | 0.6 | 1.8467 / 23.8 | element 2 |
| 5 | 27.575 | 0.19 | air |  |
| 6 | -57.519 | 2.69 | 1.7725 / 49.6 | element 3 |
| 7 | -4.345 | 0.1 | air |  |
| 8 | 21.377 | 2.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -10.589 | 2.03 | air | asphere |
| 10 | infinity | 9 | 1.7725 / 49.6 | glass block or cover glass |
| 11 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 12 | infinity | 0.007673811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.193E-04 | -4.3348E-05 | 6.5887E-07 | 2.5844E-08 |
| 9 | 0 | -1.5557E-04 | -4.4574E-05 | 8.6221E-07 | -7.6348E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.8 | mm | 0.0312 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 3 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
