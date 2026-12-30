# Projection lens, 8 elements, 7.3 mm, f/2.8

- lens: US7885009B2/example-28
- source: US7885009B2
- example: Table 28 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.3
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 7.3 mm at f/2.8, with a half field of 33
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 680 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8 | 0.8 | 1.74 / 28.3 | element 1 |
| 2 | 3.81 | 2.09 | air |  |
| 3 | 10.648 | 2 | 1.491 / 57.6 | element 2, asphere |
| 4 | 11.293 | 1.87 | air | asphere |
| 5 | -100.578 | 5 | 1.7847 / 25.7 | element 3 |
| 6 | -8.258 | 1.15 | air |  |
| 7 | infinity | 4.43 | air | stop |
| 8 | -27.693 | 0.8 | 1.8061 / 33.3 | element 4 |
| 9 | 13.37 | 2 | air |  |
| 10 | 29.487 | 3 | 1.7292 / 54.7 | element 5 |
| 11 | -10.33 | 1.35 | air |  |
| 12 | 35.206 | 0.8 | 1.8467 / 23.8 | element 6 |
| 13 | 9.006 | 3 | 1.497 / 81.5 | element 7 |
| 14 | -30.335 | 0.1 | air |  |
| 15 | 16.589 | 2 | 1.4875 / 70.2 | element 8 |
| 16 | -137.61 | 3.12 | air |  |
| 17 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 18 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 19 | infinity | -0.004357703 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.9956E-03 | -3.1215E-04 | 5.5367E-04 | -3.0257E-04 | 1.0891E-05 | 2.4675E-05 | 4.3736E-06 | -9.9757E-07 | -7.3777E-07 | -1.4447E-07 | 4.0097E-08 | 3.0984E-08 | -6.0125E-09 |
| 4 | -1 | 1.4203E-03 | 2.7631E-03 | -2.1573E-03 | 3.3427E-04 | 1.9084E-04 | 7.9333E-06 | -1.8893E-05 | -6.6959E-06 | 2.6344E-07 | 7.6795E-07 | 1.2408E-07 | -4.8733E-08 | -1.2184E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3 | mm | 0.05 | printed | Table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 7 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
