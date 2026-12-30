# Projection lens, 8 elements, 7.6 mm, f/2.8

- lens: US7885009B2/example-27
- source: US7885009B2
- example: Table 27 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.6
- f_number: 2.8
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 7.6 mm at f/2.8, with a half field of
31.8 degrees. The last block of glass stands for the prism and the cover glass of the display.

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
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.154 | 0.8 | 1.74 / 28.3 | element 1 |
| 2 | 4.067 | 1.53 | air |  |
| 3 | 7.638 | 2 | 1.491 / 57.6 | element 2, asphere |
| 4 | 7.463 | 1.52 | air | asphere |
| 5 | 43.555 | 6.18 | 1.7847 / 25.7 | element 3 |
| 6 | -9.167 | 1.15 | air |  |
| 7 | infinity | 3.9 | air | stop |
| 8 | -18.505 | 0.8 | 1.8061 / 33.3 | element 4 |
| 9 | 13.655 | 2 | air |  |
| 10 | 38.857 | 3 | 1.7292 / 54.7 | element 5 |
| 11 | -9.29 | 1.35 | air |  |
| 12 | 27.472 | 0.8 | 1.8467 / 23.8 | element 6 |
| 13 | 9.06 | 3 | 1.497 / 81.5 | element 7 |
| 14 | -37.297 | 0.1 | air |  |
| 15 | 12.834 | 2 | 1.4875 / 70.2 | element 8 |
| 16 | 66.582 | 3.4 | air |  |
| 17 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 18 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 19 | infinity | -0.00293992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.5451E-03 | -3.3929E-04 | 6.9551E-04 | -3.4108E-04 | -3.2434E-06 | 2.391E-05 | 5.2169E-06 | -6.24E-07 | -6.659E-07 | -1.5133E-07 | 2.9112E-08 | 2.6857E-08 | -4.7952E-09 |
| 4 | -1 | -4.6157E-04 | 4.6502E-03 | -2.7729E-03 | 2.3846E-04 | 2.0792E-04 | 2.0683E-05 | -1.5622E-05 | -6.6064E-06 | -4.7277E-08 | 6.0675E-07 | 9.9958E-08 | -2.6839E-08 | -1.8832E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.6 | mm | 0.0304 | printed | Table 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 7 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
