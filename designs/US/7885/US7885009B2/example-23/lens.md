# Projection lens, 8 elements, 6.2 mm, f/3

- lens: US7885009B2/example-23
- source: US7885009B2
- example: Table 23 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.2
- f_number: 3
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 6.2 mm at f/3, with a half field of 37.1
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 180 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.218 | 1.6 | 1.491 / 57.6 | element 1, asphere |
| 2 | -1589.234 | 2.5 | air | asphere |
| 3 | 13.628 | 2 | 1.8467 / 23.8 | element 2 |
| 4 | -29.306 | 0.2 | air |  |
| 5 | -35.554 | 0.8 | 1.834 / 37.2 | element 3 |
| 6 | 4.189 | 0.2 | air |  |
| 7 | 6.208 | 1.8 | 1.575 / 41.5 | element 4 |
| 8 | -24.027 | 0.5 | air |  |
| 9 | -6.585 | 4 | 1.834 / 37.2 | element 5 |
| 10 | -5.43 | 2.51 | air |  |
| 11 | 388.429 | 0.8 | 1.8467 / 23.8 | element 6 |
| 12 | 10.198 | 3 | 1.497 / 81.5 | element 7 |
| 13 | -12.171 | 0.1 | air |  |
| 14 | 10.65 | 3.2 | 1.4875 / 70.2 | element 8 |
| 15 | -43.434 | 3.14 | air |  |
| 16 | infinity | 8.6 | 1.9037 / 31.3 | glass block or cover glass |
| 17 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 18 | infinity | 0.002029681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.7985 | 1.3744E-02 | -2.6965E-03 | -1.6015E-05 | 5.2195E-05 | 1.9419E-06 | -8.5339E-07 | -9.2298E-08 | 2.3404E-09 | 2.4116E-09 | 3.2152E-10 | 1.7211E-11 | -1.7567E-11 | 9.8696E-13 |
| 2 | 157849 | 1.5492E-02 | -3.7596E-03 | 1.0268E-03 | -1.6137E-04 | -1.542E-05 | 5.5487E-06 | 9.8813E-07 | -2.1264E-08 | -3.2452E-08 | -2.1545E-09 | 1.3243E-09 | 5.16E-10 | -4.2587E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
