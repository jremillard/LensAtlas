# Zoom lens, 11 elements, 4.3 to 41.98 mm, f/1.85 to 2.78

- lens: US7133214B2/example-2
- source: US7133214B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 41.98
- f_number: 1.85 to 2.78
- half_field_deg: 27.6 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image-taking apparatus
having the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.3 to 41.98 mm at
f/1.85 to 2.78, with a half field of 27.6 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 1.85 | 27.6 | 0.6 | 10.72 | 4.92 | 3.08 | 1.786235 |
| 2 | 10.18 | not given | not given | 5.67 | 5.66 | 2.46 | 5.53 | 1.78344 |
| 3 | 41.98 | 2.78 | 3.05 | 10.73 | 0.59 | 5.49 | 2.5 | 1.8044 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.535 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 15.053 | 4.68 | 1.6779 / 55.3 | element 2 |
| 3 | -80.859 | 0.17 | air |  |
| 4 | 11.782 | 2.3 | 1.58913 / 61.1 | element 3 |
| 5 | 25.562 | d5 | air |  |
| 6 | 24.187 | 0.5 | 1.883 / 40.8 | element 4 |
| 7 | 4.223 | 2 | air |  |
| 8 | -5.177 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 6.099 | 1.75 | 1.84666 / 23.9 | element 6 |
| 10 | -33.278 | d10 | air |  |
| 11 | 7.877 | 1.78 | 1.8061 / 40.7 | element 7, asphere |
| 12 | 53.544 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 14.992 | 0.6 | 1.84666 / 23.9 | element 8 |
| 15 | 4.999 | 0.02 | air |  |
| 16 | 5.035 | 2.41 | 1.48749 / 70.2 | element 9 |
| 17 | -97.681 | d17 | air |  |
| 18 | 9.539 | 2.22 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -13.174 | 0.5 | 1.84666 / 23.9 | element 11 |
| 20 | -19.776 | d20 | air |  |
| 21 | infinity | 3.6 | 1.51633 / 64.1 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.94136 | 1.7496E-05 | 5.5948E-07 | 2.1673E-08 | 3.2009E-11 |
| 18 | -0.86724 | -1.3998E-04 | -9.0799E-07 | 7.5672E-08 | 9.7898E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.0172 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 10.18 | mm | 0.0407 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 41.98 | mm | 0.168 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
