# Projection lens, 8 elements, 6 mm, f/3

- lens: US7885009B2/example-22
- source: US7885009B2
- example: Table 22 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6
- f_number: 3
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/3, with a half field of 38
degrees. The last block of glass stands for the prism and the cover glass of the display.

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
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.278 | 0.8 | 1.491 / 57.5 | element 1, asphere |
| 2 | -16.868 | 5.938 | air | asphere |
| 3 | -108.889 | 2 | 1.8467 / 23.8 | element 2 |
| 4 | -11.021 | 0.25 | air |  |
| 5 | -5.87 | 0.8 | 1.834 / 37.2 | element 3 |
| 6 | 6.476 | 0.2 | air |  |
| 7 | 9.587 | 1.8 | 1.575 / 41.5 | element 4 |
| 8 | -19.534 | 0.242 | air |  |
| 9 | 431.562 | 5 | 1.834 / 37.2 | element 5 |
| 10 | -7.366 | 5.1 | air |  |
| 11 | 22612.635 | 0.8 | 1.8467 / 23.8 | element 6 |
| 12 | 8.989 | 3 | 1.497 / 81.6 | element 7 |
| 13 | -14.934 | 0.1 | air |  |
| 14 | 12.515 | 2.3 | 1.4875 / 70.2 | element 8 |
| 15 | -33.06 | 2.5 | air |  |
| 16 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 17 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 18 | infinity | 0.199 | air |  |
| 19 | infinity | 0.001286833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.9588E-02 | -4.9827E-03 | 2.4413E-04 | 5.9265E-05 | -1.0185E-06 | -1.1003E-06 | -7.2421E-08 | 8.3668E-09 | 2.6983E-09 | 2.2473E-10 | -7.4684E-12 | -1.9011E-11 | 1.7363E-12 |
| 2 | -1 | 1.9191E-02 | -5.1422E-03 | 8.8385E-04 | -1.1695E-04 | -8.8397E-06 | 4.643E-06 | 5.9892E-07 | -9.0173E-08 | -4.1461E-08 | -3.4133E-09 | 1.0835E-09 | 4.4459E-10 | -6.5512E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.038 | printed | Table 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
