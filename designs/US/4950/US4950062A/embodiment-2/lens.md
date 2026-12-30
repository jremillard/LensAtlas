# Projection lens, 6 elements, 135 mm, f/1.3

- lens: US4950062A/embodiment-2
- source: US4950062A
- example: Embodiment 2 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 1.3
- half_field_deg: 22.5
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens". It
has 6 elements and 5 aspheric surfaces. The focal length is 135 mm at f/1.3, with a half field of
22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.525 | 13.2 | 1.493834 / 56.9 | element 1, asphere |
| 2 | 434.415 | 56.25 | air | asphere |
| 3 | 131.98 | 26.5 | 1.518253 / 64 | element 2 |
| 4 | -177.338 | 0.5 | air |  |
| 5 | -169.475 | 4.8 | 1.624084 / 36.1 | element 3 |
| 6 | 726.239 | 16.3 | air |  |
| 7 | 182.769 | 16.3 | 1.493834 / 56.9 | element 4, asphere |
| 8 | -215.972 | 75.01 | air | asphere |
| 9 | -52.111 | 5 | 1.493834 / 56.9 | element 5, asphere |
| 10 | -61.111 | 9 | 1.4 | element 6 |
| 11 | infinity | 10.4 | 1.54 |  |
| 12 | infinity | -14.97736 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.689418 | 4.69642E-08 | -3.39527E-12 | 4.58348E-15 | 1.88991E-19 |
| 2 | 0 | 1.04113E-07 | 8.82672E-12 | 1.89312E-15 | 4.80433E-19 |
| 7 | 3.34565 | 4.28321E-08 | 5.99839E-11 | 2.13308E-15 | -4.03161E-18 |
| 8 | 0 | 1.50827E-07 | 7.09977E-11 | -9.03071E-15 | -3.06209E-18 |
| 9 | -0.521866 | -1.37984E-06 | 4.65791E-10 | -1.31671E-13 | 4.80722E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens projects the picture of a cathode ray tube. The table counts from the screen. Surfaces 10
  to 12 are the cooling liquid and the face plate of the tube.
- The printed ratio d12/f1 follows from the table. The text prints 1.5818253 for the glass with the
  Abbe number 64.0; it is 1.518253, as in embodiment 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
