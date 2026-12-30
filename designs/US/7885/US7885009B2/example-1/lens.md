# Projection lens, 4 elements, 10.6 mm, f/3.01

- lens: US7885009B2/example-1
- source: US7885009B2
- example: Table 1 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.6
- f_number: 3.01
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 4 elements and 2 aspheric surfaces. The focal length is 10.6 mm at f/3.01, with a half field of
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
| 1 | 35.292 | 1.587 | 1.8467 / 23.8 | element 1 |
| 2 | -57.959 | 1.6 | air |  |
| 3 | infinity | 1.573 | air | stop |
| 4 | infinity | 2.71 | air |  |
| 5 | -4.598 | 0.6 | 1.8467 / 23.8 | element 2 |
| 6 | -176.127 | 0.369 | air |  |
| 7 | -15.853 | 3.356 | 1.7292 / 54.7 | element 3 |
| 8 | -5.538 | 0.2 | air |  |
| 9 | 12.719 | 3.735 | 1.7292 / 54.7 | element 4, asphere |
| 10 | -27.956 | 1.12 | air | asphere |
| 11 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 12 | infinity | 1.5 | air |  |
| 13 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 14 | infinity | -0.001026355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.0511E-04 | -2.0677E-06 | 8.9228E-08 | 6.6687E-10 |
| 10 | 0 | 2.4747E-06 | -2.0036E-06 | 8.4753E-10 | 3.0023E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6 | mm | 0.0424 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 3 and 4, and does not say which one is the stop. Used is
  surface 3, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
