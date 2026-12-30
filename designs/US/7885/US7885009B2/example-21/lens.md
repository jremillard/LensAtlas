# Projection lens, 7 elements, 6.2 mm, f/3

- lens: US7885009B2/example-21
- source: US7885009B2
- example: Table 21 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.2
- f_number: 3
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 7 elements and 2 aspheric surfaces. The focal length is 6.2 mm at f/3, with a half field of 37.4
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
- Half field: 37.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.87 | 1 | 1.491 / 57.6 | element 1, asphere |
| 2 | -1063.593 | 2.86 | air | asphere |
| 3 | 16.949 | 0.8 | 1.8348 / 42.7 | element 2 |
| 4 | 3.69 | 0.2 | air |  |
| 5 | 4.684 | 2 | 1.8467 / 23.8 | element 3 |
| 6 | 33.361 | 2.45 | air |  |
| 7 | -6.759 | 2 | 1.834 / 37.2 | element 4 |
| 8 | -5.04 | 0.5 | air |  |
| 9 | -21.28 | 0.8 | 1.8467 / 23.8 | element 5 |
| 10 | 9.005 | 2.5 | 1.497 / 81.5 | element 6 |
| 11 | -8.452 | 1 | air |  |
| 12 | 15.82 | 2.5 | 1.7725 / 49.6 | element 7 |
| 13 | -20.89 | 2.69 | air |  |
| 14 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 15 | infinity | 2.1 | 1.5163 / 64.1 | glass block or cover glass |
| 16 | infinity | 0.00474128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.0975 | 1.2541E-02 | -2.1932E-03 | -2.692E-05 | 2.136E-05 | 6.4975E-06 | 2.7751E-08 | -1.1562E-07 | -2.0856E-08 | -1.1623E-09 | 2.1241E-10 | 8.3189E-11 | -3.0606E-13 | 2.6808E-12 |
| 2 | -1138401 | 1.1279E-02 | -6.6282E-04 | -2.5233E-04 | -8.0203E-05 | 2.1792E-05 | 9.3111E-06 | 4.7662E-07 | -3.3828E-07 | -1.2945E-07 | -2.1756E-08 | 2.052E-09 | 4.2117E-09 | -4.5874E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 is next to the place where the chief rays cross the axis at the first position, when the
  light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
