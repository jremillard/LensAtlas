# Compact camera lens, 6 elements, 11.89 mm, f/1.85

- lens: US9594232B2/example-2
- source: US9594232B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.89
- f_number: 1.85
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 11.89 mm at f/1.85, with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 10.927 | 1.411 | 1.85 / 40 | asphere |
| 3 | -249.9 | 0.3 | air | asphere |
| 4 | 17.968 | 0.55 | 1.64 / 24 | asphere |
| 5 | 5.297 | 0.611 | air | asphere |
| 6 | 14.966 | 2.77 | 1.535 / 57 | asphere |
| 7 | -7.645 | 0.1 | air | asphere |
| 8 | 7.92 | 1.37 | 1.64 / 24 | asphere |
| 9 | 5.19 | 2.29 | air | asphere |
| 10 | -13.044 | 1.49 | 1.535 / 57 | asphere |
| 11 | -3.398 | 0.15 | air | asphere |
| 12 | -50.21 | 1.78 | 1.535 / 57 | asphere |
| 13 | 3.84 | 1.01 | air | asphere |
| 14 | infinity | 0.3 | 1.5233 / 54.517 | plane plate |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.5 | 1.5167 / 64.167 | plane plate |
| 17 | infinity | 1.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -14.77751 | 6.16513E-04 | -1.022E-04 | 1.06E-07 | 5.37E-08 | -7.16E-09 | 4.77E-10 | 0 |
| 3 | 0 | 1.057971E-03 | -2.778E-04 | 1.77E-05 | -8.7E-07 | 2.22E-08 | 3E-10 | 0 |
| 4 | 9.981192 | -1.221668E-03 | -1.16E-04 | 1.49E-05 | -9.76E-07 | 2.86E-08 | 7.47E-11 | 0 |
| 5 | -4.36996 | -9.05178E-04 | 5.043E-05 | 3.67E-07 | -2.16E-07 | 6.32E-09 | 5.66E-11 | 0 |
| 6 | -5.040972 | 2.60241E-04 | -7.08E-05 | 7.68E-06 | -3.47E-07 | 1.03E-08 | -1.59E-10 | 0 |
| 7 | -13.42125 | -1.954462E-03 | 1.266E-04 | -7.81E-06 | 2.2E-07 | -2.07E-09 | 1.64E-11 | 0 |
| 8 | -1.730793 | -9.92721E-04 | 6.701E-05 | -2.35E-06 | 3.47E-08 | -9.51E-10 | 3.41E-11 | -2.3E-12 |
| 9 | -6.222496 | 1.496533E-03 | -1.122E-04 | 8.65E-06 | -3.83E-07 | 7.01E-09 | 8.39E-11 | -4.7E-12 |
| 10 | -2.085693 | 2.514296E-03 | -2.77E-04 | 2.98E-05 | -1.67E-06 | 4.52E-08 | -6.51E-10 | 3.85E-15 |
| 11 | -5.536593 | -4.87966E-04 | -5.094E-05 | 2.02E-05 | -1.01E-06 | 1.85E-08 | -1.89E-10 | 8.25E-13 |
| 12 | 0 | -2.302029E-03 | -2.74E-04 | 5.09E-05 | -3.63E-06 | 1.26E-07 | -1.72E-09 | -9.4E-13 |
| 13 | -8.788302 | -2.82851E-03 | 1.279E-04 | -4.4E-06 | 8.29E-08 | -7.83E-10 | 2.41E-12 | -1E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.89 | mm | 0.19024 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices, radii and spaces are printed with two decimals only, so the focal length and the image
  place follow only roughly.
- Table 7 has the focal lengths (11.89 and 10.62 mm), the half fields (32.9 and 37.3 degrees) or the
  total lengths of the second and third lens exchanged against each other. Here each lens has the
  values that follow from its own table.
- The patent prints an image height of 8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
