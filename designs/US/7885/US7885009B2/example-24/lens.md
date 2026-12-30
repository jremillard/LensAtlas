# Projection lens, 8 elements, 6.3 mm, f/2.8

- lens: US7885009B2/example-24
- source: US7885009B2
- example: Table 24 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.3
- f_number: 2.8
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 6.3 mm at f/2.8, with a half field of
36.8 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 680 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.206 | 1.6 | 1.491 / 57.6 | element 1, asphere |
| 2 | -854.287 | 2.5 | air | asphere |
| 3 | 14.407 | 2 | 1.8467 / 23.8 | element 2 |
| 4 | -26.255 | 0.06 | air |  |
| 5 | -61.492 | 0.8 | 1.834 / 37.2 | element 3 |
| 6 | 4.34 | 0.2 | air |  |
| 7 | 6.109 | 1.8 | 1.575 / 41.5 | element 4 |
| 8 | -54.407 | 0.5 | air |  |
| 9 | -6.609 | 4 | 1.834 / 37.2 | element 5 |
| 10 | -5.485 | 2.2 | air |  |
| 11 | 479.799 | 0.8 | 1.8467 / 23.8 | element 6 |
| 12 | 9.706 | 3 | 1.497 / 81.5 | element 7 |
| 13 | -12.037 | 0.1 | air |  |
| 14 | 10.428 | 3.2 | 1.4875 / 70.2 | element 8 |
| 15 | -40.991 | 3.14 | air |  |
| 16 | infinity | 8.6 | 1.9037 / 31.3 | glass block or cover glass |
| 17 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 18 | infinity | -0.004318938 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.7986 | 1.3729E-02 | -2.6533E-03 | -1.7033E-05 | 5.1555E-05 | 1.8965E-06 | -8.4746E-07 | -8.9919E-08 | 2.8009E-09 | 2.4766E-09 | 3.2774E-10 | 1.7242E-11 | -1.773E-11 | 9.3789E-13 |
| 2 | 45612 | 1.5484E-02 | -3.6993E-03 | 1.0665E-03 | -1.5997E-04 | -1.6658E-05 | 5.2724E-06 | 9.7924E-07 | -7.6163E-09 | -2.607E-08 | -1.0043E-10 | 1.8972E-09 | 6.6535E-10 | -4.811E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.0252 | printed | Table 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
