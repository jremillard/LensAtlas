# Projection lens, 13 elements, focal length 1, f/2

- lens: US7436597B2/example-5
- source: US7436597B2
- example: Table 9 in text.md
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

- Object at a distance of 106.319 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.555 | 1.164 | 1.491 / 57.6 | element 1, asphere |
| 2 | -16.59 | 1.164 | air | asphere |
| 3 | 14.087 | 0.382 | 1.84666 / 23.8 | element 2 |
| 4 | 5.304 | 3.005 | air |  |
| 5 | -10.038 | 0.258 | 1.6516 / 58.5 | element 3 |
| 6 | 3.324 | 2.814 | 1.60342 / 38 | element 4 |
| 7 | -3.324 | 0.258 | 1.804 / 46.6 | element 5 |
| 8 | 78.839 | 14.723 | air |  |
| 9 | infinity | 2.166 | air | stop |
| 10 | 4.629 | 0.75 | 1.84666 / 23.8 | element 6 |
| 11 | 15.751 | 1.579 | air |  |
| 12 | -17.087 | 0.199 | 1.804 / 46.6 | element 7 |
| 13 | 2.782 | 1.677 | 1.497 / 81.6 | element 8 |
| 14 | -4.932 | 0.033 | air |  |
| 15 | -4.446 | 0.416 | 1.491 / 57.6 | element 9, asphere |
| 16 | -7.151 | 0.033 | air | asphere |
| 17 | 12.318 | 1.321 | 1.48749 / 70.2 | element 10 |
| 18 | -2.995 | 0.216 | 1.834 / 37.2 | element 11 |
| 19 | 6.936 | 1.315 | 1.497 / 81.6 | element 12 |
| 20 | -6.024 | 0.05 | air |  |
| 21 | 22.705 | 1.602 | 1.497 / 81.6 | element 13 |
| 22 | -4.134 | 3.904 | air |  |
| 23 | infinity | 6.185 | 1.51633 / 64.1 | glass block or cover glass |
| 24 | infinity | 0.001198076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.197E-03 | 1.402E-02 | -2.063E-03 | -3.514E-04 | 1.356E-04 | -8.434E-06 | -1.271E-06 | 1.224E-07 | 1.082E-08 | -1.143E-09 |
| 2 | -3.798 | -8.732E-03 | 1.322E-02 | -2.012E-03 | -4.304E-05 | 1.15E-05 | -1.56E-06 | 1.807E-06 | -9.642E-08 | -5.912E-08 | 6.15E-09 |
| 15 | 0 | 0 | 1.108E-02 | 0 | 3.978E-04 | 0 | -5.396E-05 | 0 | 1.186E-05 | 0 | 0 |
| 16 | 0 | 0 | 1.152E-02 | 0 | 4.553E-04 | 0 | -5.034E-05 | 0 | 1.469E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives half fields of 44.4 to 44.7 degrees and F-numbers of 2.00 to 2.01 for all five
  examples together; used are 44.5 degrees and 2.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
