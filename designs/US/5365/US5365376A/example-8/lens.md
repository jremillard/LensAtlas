# Zoom lens, 5 elements, 36.19 to 102 mm, f/4.6 to 8.8

- lens: US5365376A/example-8
- source: US5365376A
- example: Example 8 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 102
- f_number: 4.6 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 36.19 to 102 mm at f/4.6 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 36.19 | 4.6 | 30.9 | 10.93 | 1.5 | 17.1 | 7.110105 |
| 2 | 64.02 | not given | not given | 10.64 | 1.79 | 6.52 | 34.03051 |
| 3 | 102 | 8.8 | 12 | 9.92 | 2.51 | 0.82 | 70.09086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.178 | 1.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 17.28 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 62.072 | 5 | 1.497 / 81.6 | element 2 |
| 5 | -14.223 | d5 | air | asphere |
| 6 | -26.049 | 1.5 | 1.80518 / 25.4 | element 3 |
| 7 | -28.375 | d7 | air |  |
| 8 | -112.885 | 4 | 1.54814 / 45.8 | element 4 |
| 9 | -29.063 | 4.64 | air | asphere |
| 10 | -17.13 | 1.7 | 1.7725 / 49.6 | element 5 |
| 11 | 123.475 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.611E-05 | -1.98299E-07 | -1.29356E-09 | 0 |
| 5 | 0 | 3.30453E-05 | 5.69713E-08 | 0 | 0 |
| 9 | 0 | -2.66865E-05 | 1.00677E-07 | -1.15295E-09 | 4.13689E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 64.02 | mm | 0.256 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 9: the patent prints E = -4.13689 x 10^-12. The minus sign is taken as a misprint: with
  plus the image at the edge of the field is 14 times sharper at the short end and 1.6 times sharper
  at the long end, and example 2 also has a plus sign for this term. The focal lengths do not depend
  on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
