# Projection lens, 5 elements, 5.1 mm, f/3

- lens: US7885009B2/example-10
- source: US7885009B2
- example: Table 10 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.1
- f_number: 3
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 5 elements and 4 aspheric surfaces. The focal length is 5.1 mm at f/3, with a half field of 43.2
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 125 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.189 | 1.02 | 1.8035 / 40.4 | element 1, asphere |
| 2 | 4.943 | 4.586 | air | asphere |
| 3 | 23.728 | 4.711 | 1.8052 / 25.4 | element 2 |
| 4 | -10.99 | 1.295 | air |  |
| 5 | infinity | 3.096 | air | stop |
| 6 | 174.208 | 2.464 | 1.8467 / 23.8 | element 3 |
| 7 | 6.163 | 4.099 | 1.497 / 81.5 | element 4 |
| 8 | -9.04 | 0.329 | air |  |
| 9 | -146.146 | 4.344 | 1.5687 / 58.6 | element 5, asphere |
| 10 | -7.37 | 1.123 | air | asphere |
| 11 | infinity | 13.6 | 1.5163 / 64.1 | glass block or cover glass |
| 12 | infinity | 0.01125065 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.7351E-03 | 7.4606E-03 | -3.7709E-03 | 6.2994E-04 | -2.7394E-06 | -2.1608E-05 | 5.4335E-06 | 3.3048E-07 | -2.0347E-07 | -5.7428E-08 | 1.2638E-08 | 3.5689E-09 | -1.039E-09 | 6.9624E-11 | -6.3417E-25 | 6.821E-26 | 6.7382E-28 | 6.7382E-30 |
| 2 | -1 | 1.4208E-02 | -6.4363E-03 | 1.1221E-02 | -6.6982E-03 | 1.5783E-03 | -7.0219E-05 | -3.6921E-05 | 7.2058E-06 | 7.2865E-06 | -4.7841E-06 | 9.5714E-07 | -5.8873E-08 | 7.5887E-22 | -3.5236E-22 | 6.7658E-24 | 6.7382E-26 | 6.7382E-28 | 6.7382E-30 |
| 9 | -1 | 1.4934E-03 | -8.7648E-05 | -5.075E-04 | 5.2215E-05 | 3.0917E-05 | -2.8042E-06 | -1.3774E-06 | -9.003E-08 | 3.7219E-08 | 1.0919E-08 | 3.937E-10 | -3.4796E-10 | -8.9059E-11 | 1.7768E-11 | -4.9916E-13 | 3.354E-24 | 7.5361E-28 | 6.5353E-30 |
| 10 | -1 | 3.6851E-04 | 5.5457E-04 | -3.8292E-04 | -1.3459E-05 | 2.987E-05 | -3.147E-06 | -5.3783E-07 | 2.2632E-08 | 8.4887E-09 | 1.5557E-09 | 4.0942E-12 | -6.6117E-11 | -4.2202E-12 | 2.1451E-12 | -1.5305E-13 | -1.4483E-21 | -6.9814E-29 | 7.4079E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.021 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls surface 5 a mask. It limits the light, so it is used as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
