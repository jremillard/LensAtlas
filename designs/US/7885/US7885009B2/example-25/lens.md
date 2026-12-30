# Projection lens, 8 elements, 6 mm, f/3

- lens: US7885009B2/example-25
- source: US7885009B2
- example: Table 25 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6
- f_number: 3
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at f/3, with a half field of 38.1
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 680 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.705 | 0.8 | 1.74 / 28.3 | element 1 |
| 2 | 4.353 | 1.283 | air |  |
| 3 | 24.46 | 0.8 | 1.491 / 57.5 | element 2, asphere |
| 4 | 9.115 | 2.066 | air | asphere |
| 5 | 25.576 | 7.467 | 1.7618 / 26.5 | element 3 |
| 6 | -9.353 | 4.271 | air |  |
| 7 | 92.133 | 0.8 | 1.8348 / 42.7 | element 4 |
| 8 | 8.567 | 2 | air |  |
| 9 | 17.311 | 3 | 1.4875 / 70.2 | element 5 |
| 10 | -7.889 | 1.45 | air |  |
| 11 | 48.501 | 0.8 | 1.8467 / 23.8 | element 6 |
| 12 | 9.976 | 3 | 1.497 / 81.6 | element 7 |
| 13 | -18.39 | 0.1 | air |  |
| 14 | 16.077 | 2 | 1.4875 / 70.2 | element 8 |
| 15 | -54.42 | 2.5 | air |  |
| 16 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 17 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 18 | infinity | 0.199 | air |  |
| 19 | infinity | -0.001513542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1694E-02 | -7.6083E-04 | -3.7624E-04 | -2.5041E-05 | 3.1362E-05 | 4.9472E-06 | -9.7992E-07 | -4.8235E-07 | -3.5286E-08 | 2.5192E-08 | 7.9011E-09 | -1.5843E-09 |
| 4 | -1 | 1.1261E-02 | -9.1131E-05 | -5.6267E-04 | 5.0774E-06 | 2.2289E-05 | 5.2798E-06 | -1.1635E-06 | -7.1628E-07 | -1.72E-08 | 6.0047E-08 | 1.7823E-08 | -5.3066E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.025 | printed | Table 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
