# Projection lens, 13 elements, focal length 1, f/2

- lens: US7436597B2/example-4
- source: US7436597B2
- example: Table 7 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2, with a half field of 44.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 118.697 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.279 | 1.172 | 1.491 / 57.6 | element 1, asphere |
| 2 | -13.253 | 0.688 | air | asphere |
| 3 | 12.75 | 0.42 | 1.84666 / 23.8 | element 2 |
| 4 | 5.17 | 3.635 | air |  |
| 5 | -26.935 | 0.261 | 1.713 / 53.9 | element 3 |
| 6 | 3.025 | 2.93 | 1.6398 / 34.5 | element 4 |
| 7 | -3.78 | 1.339 | 1.804 / 46.6 | element 5 |
| 8 | 11.568 | 12.934 | air |  |
| 9 | infinity | 2.849 | air | stop |
| 10 | 4.674 | 0.81 | 1.84666 / 23.8 | element 6 |
| 11 | 16.877 | 1.261 | air |  |
| 12 | -22.725 | 0.209 | 1.804 / 46.6 | element 7 |
| 13 | 3.042 | 1.587 | 1.497 / 81.6 | element 8 |
| 14 | -6.397 | 0.05 | air |  |
| 15 | -5.014 | 0.42 | 1.491 / 57.6 | element 9, asphere |
| 16 | -9.59 | 0.05 | air | asphere |
| 17 | 7.406 | 1.527 | 1.48749 / 70.2 | element 10 |
| 18 | -3.069 | 0.221 | 1.834 / 37.2 | element 11 |
| 19 | 5.567 | 1.381 | 1.497 / 81.6 | element 12 |
| 20 | -6.976 | 0.067 | air |  |
| 21 | 13.289 | 1.602 | 1.497 / 81.6 | element 13 |
| 22 | -4.545 | 3.853 | air |  |
| 23 | infinity | 6.387 | 1.51633 / 64.1 | glass block or cover glass |
| 24 | infinity | -0.003730728 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.794E-03 | 1.401E-02 | -1.999E-03 | -3.814E-04 | 1.304E-04 | -7.213E-06 | -1.156E-06 | 1.075E-07 | 8.136E-09 | -1.083E-09 | -6.686E-12 | 2.059E-12 | 4.14E-13 | 3.868E-14 | -1.935E-15 | -1.17E-15 | -1.837E-16 | 2.609E-17 |
| 2 | -3.798 | -1.03E-02 | 1.416E-02 | -2.407E-03 | -2.536E-05 | 1.598E-05 | -1.233E-06 | 1.654E-06 | -1.035E-07 | -5.533E-08 | 6.147E-09 | 1.148E-11 | 2.518E-12 | 6.104E-15 | -1.374E-13 | -1.934E-14 | -9.989E-16 | 5.613E-16 | -2.892E-17 |
| 15 | 0 | 0 | 1.682E-02 | 0 | -9.533E-04 | 0 | 3.533E-05 | 0 | 6.355E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 1.604E-02 | 0 | -7.03E-04 | 0 | -4.415E-07 | 0 | 8.291E-06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives half fields of 44.4 to 44.7 degrees and F-numbers of 2.00 to 2.01 for all five
  examples together; used are 44.5 degrees and 2.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
