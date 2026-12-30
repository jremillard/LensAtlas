# Compact camera lens, 6 elements, 10.62 mm, f/1.88

- lens: US9594232B2/example-3
- source: US9594232B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.62
- f_number: 1.88
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 10.62 mm at f/1.88, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 8.61 | 0.92 | 1.62 / 64 | asphere |
| 3 | 30.25 | 0.1 | air | asphere |
| 4 | 4.48 | 0.4 | 1.61 / 26.65 | asphere |
| 5 | 3.21 | 0.76 | air | asphere |
| 6 | 20 | 2.28 | 1.535 / 57 | asphere |
| 7 | -5.18 | 0.1 | air | asphere |
| 8 | 5.98 | 0.85 | 1.64 / 24 | asphere |
| 9 | 3.63 | 2.14 | air | asphere |
| 10 | -10.3 | 1.92 | 1.535 / 57 | asphere |
| 11 | -2.65 | 0.15 | air | asphere |
| 12 | -168.01 | 1.59 | 1.535 / 57 | asphere |
| 13 | 2.92 | 1.14 | air | asphere |
| 14 | infinity | 0.3 | 1.5233 / 54.517 | plane plate |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.5 | 1.5167 / 64.167 | plane plate |
| 17 | infinity | 1.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.32 | 1.132E-03 | -2.07E-04 | -4.32E-06 | 5.37E-08 | -2.65E-08 | 0 |
| 3 | 0 | 2.3E-03 | -5.8E-04 | 2.38E-05 | -1.51E-06 | 4.77E-08 | 0 |
| 4 | -7.88 | -1.92E-03 | -1.95E-04 | 2.12E-05 | -2.01E-06 | 6.13E-08 | 0 |
| 5 | -4.54 | -1.49E-03 | -1.03E-04 | 1.82E-05 | -1.69E-06 | 4.79E-08 | 0 |
| 6 | 0 | 4.34E-04 | -2.57E-04 | 1.37E-05 | -2.68E-07 | 6.44E-09 | 0 |
| 7 | -10.35 | -3.36E-03 | 9E-05 | 1.23E-06 | -5.17E-07 | 2E-08 | 0 |
| 8 | -0.41 | -5.03E-03 | 2.16E-04 | -4.47E-06 | 9.9E-08 | -6.5E-09 | 0 |
| 9 | -5.66 | 8.22E-04 | -1.58E-04 | 1.31E-05 | -4.9E-07 | 5.1E-09 | 0 |
| 10 | 2.34 | 2.82E-03 | -2.33E-04 | 2.8E-05 | -1.56E-06 | 9.95E-09 | 8.52E-10 |
| 11 | -4.24 | -1.93E-03 | -5.7E-05 | 2.51E-05 | -1.18E-06 | -1.78E-08 | 1.42E-09 |
| 12 | 0 | -3.69E-03 | -2.79E-04 | 6.02E-05 | -4.58E-06 | 1.53E-07 | -1.9E-09 |
| 13 | -7.31 | -3.83E-03 | 2E-04 | -7.71E-06 | 1.61E-07 | -1.73E-09 | 7.16E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.62 | mm | 0.16992 | printed | lens table in text.md |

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
